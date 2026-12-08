"""Blind grading of the "apply" cases.

For each case with "with" and "without" runs: copy the pages into a fresh temp
folder as A.html, B.html, ... in shuffled order (HTML comments removed), keep
the key in a private folder, and run one `claude -p` grader in the temp folder.
The grader sees only the task and the lettered pages, never which used the
skill. After grading, the key is applied and the result written to
<run dir>/blind-grades.json.

Usage: python3 blind_grade.py <run dir> <evals.json> <private key dir>
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time

MODEL = "claude-opus-5-5"

RUBRIC = """You are grading {n} HTML mockups (files {letters} in this folder) that different designers made for the same task.

The task they were given:
---
{task}
---

Score each page from 1 to 10 on one question: does the page lead with the decision that changes what the end user gets, show the end user's path, preview what the end user will receive, show readiness checks, and keep rare settings out of the way?

Read every file. You may open them in headless Chrome if you want to see them rendered:
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=<out.png> --window-size=1280,2400 file://<path>
Judge each page on its own merits and use the whole scale.

Reply with only a JSON object, no other text, in this shape:
{{"A": {{"score": 7, "reason": "one or two sentences"}}, "B": {{...}}, ...}}"""


def grade_case(case, run_dir, key_dir):
    case_dir = os.path.join(run_dir, case["name"])
    pages = sorted(f[:-5] for f in os.listdir(case_dir) if f.endswith(".html"))
    order = pages[:]
    random.SystemRandom().shuffle(order)
    letters = [chr(ord("A") + i) for i in range(len(order))]
    key = dict(zip(letters, order))
    with open(os.path.join(key_dir, f'key-{case["name"]}.json'), "w") as f:
        json.dump(key, f, indent=2)

    work = tempfile.mkdtemp(prefix="review-")
    for letter, name in key.items():
        html = open(os.path.join(case_dir, name + ".html"), encoding="utf-8", errors="replace").read()
        with open(os.path.join(work, letter + ".html"), "w") as f:
            f.write(re.sub(r"<!--.*?-->", "", html, flags=re.S))

    prompt = RUBRIC.format(n=len(letters), letters=", ".join(l + ".html" for l in letters), task=case["prompt"])
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    p = subprocess.run(["claude", "-p", prompt, "--model", MODEL, "--output-format", "json", "--max-turns", "40",
                        "--setting-sources", "project,local", "--no-session-persistence",
                        "--permission-mode", "bypassPermissions"],
                       cwd=work, env=env, capture_output=True, text=True, timeout=2400)
    shutil.rmtree(work, ignore_errors=True)
    try:
        reply = json.loads(p.stdout).get("result", "")
        scores = json.loads(re.search(r"\{.*\}", reply, re.S).group(0))
    except (ValueError, AttributeError):
        raw = os.path.join(run_dir, f'grader-reply-{case["name"]}-{time.strftime("%Y%m%d-%H%M%S")}.txt')
        with open(raw, "w") as f:
            f.write(p.stdout + p.stderr)
        print(f'{case["name"]}: grader reply is not valid JSON. Raw reply saved to {raw}', flush=True)
        return {"error": "grader reply is not valid JSON", "raw_reply": raw}

    unblinded = {key[l]: {"letter": l, **scores[l]} for l in letters if l in scores}
    means = {}
    for cond in ("with", "without"):
        vals = [v["score"] for name, v in unblinded.items() if name.startswith(cond + "-")]
        means[cond] = round(sum(vals) / len(vals), 2) if vals else None
    return {"pages": unblinded, "mean": means, "grader_reply": reply}


def main():
    run_dir, spec_path, key_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(key_dir, exist_ok=True)
    spec = json.load(open(spec_path))
    out = {}
    for case in spec["evals"]:
        if "without" in case["conditions"]:
            out[case["name"]] = grade_case(case, run_dir, key_dir)
            print(case["name"], out[case["name"]].get("mean"), flush=True)
    with open(os.path.join(run_dir, "blind-grades.json"), "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
