"""Behaviour test runner: run each case in evals.json with `claude -p` in a fresh temp project.

"with" runs copy the skill into <project>/.claude/skills/goal-first-design.
"without" runs get no skill. Only project settings load (--setting-sources
project,local), so a copy of the skill in ~/.claude/skills is never seen.

Each output is saved as <out dir>/<case>/<cond>-<n>.html with a
<cond>-<n>.meta.json beside it (status, Skill calls, final reply, files found).

Usage: python3 run_behaviour.py <evals.json> <skill dir> <out dir> [runs]
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

MODEL = "claude-opus-5-5"
MAX_TURNS = 40
WORKERS = 6
TIMEOUT_S = 2400
SKILL = "goal-first-design"
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def run_case(case, cond, n, skill_dir, out_dir, save_instruction):
    proj = os.path.realpath(tempfile.mkdtemp(prefix="proj-"))  # realpath, so /private/var/... paths get stripped too
    if cond == "with":
        shutil.copytree(skill_dir, os.path.join(proj, ".claude", "skills", SKILL))
    for f in case.get("files", []):
        os.makedirs(os.path.join(proj, os.path.dirname(f)), exist_ok=True)
        shutil.copy(os.path.join(REPO, f), os.path.join(proj, f))
    prompt = case["prompt"] if "output_file" in case else case["prompt"] + " " + save_instruction
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    cmd = ["claude", "-p", prompt, "--model", MODEL, "--output-format", "stream-json", "--verbose",
           "--max-turns", str(MAX_TURNS), "--setting-sources", "project,local", "--no-session-persistence",
           "--permission-mode", "bypassPermissions"]
    start, status = time.time(), "ok"
    try:
        p = subprocess.run(cmd, cwd=proj, env=env, capture_output=True, text=True, timeout=TIMEOUT_S)
        out = p.stdout
    except subprocess.TimeoutExpired as ex:
        status, out = "timeout", ex.stdout or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")

    skill_calls, result = [], None
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use" and c["name"] == "Skill":
                    skill_calls.append(c["input"].get("skill"))
        elif e.get("type") == "result":
            result = e
    if status == "ok" and (result is None or result.get("is_error")):
        status = (result or {}).get("subtype", "error")

    # Find the page: the named output file, or the newest HTML file outside .claude/.
    found = []
    for dirpath, dirs, files in os.walk(proj):
        dirs[:] = [d for d in dirs if d not in (".claude", "node_modules", ".git")]
        found += [os.path.join(dirpath, f) for f in files if f.endswith(".html")]
    if "output_file" in case:
        page = os.path.join(proj, case["output_file"])
    else:
        page = max(found, key=os.path.getmtime) if found else None

    dest = os.path.join(out_dir, case["name"])
    os.makedirs(dest, exist_ok=True)
    base = os.path.join(dest, f"{cond}-{n}")
    if page and os.path.exists(page):
        shutil.copy(page, base + ".html")
    meta = {"case": case["name"], "condition": cond, "run": n, "status": status,
            "num_turns": (result or {}).get("num_turns"), "duration_s": round(time.time() - start),
            "cost_usd": (result or {}).get("total_cost_usd"), "skill_calls": skill_calls,
            "page_saved": bool(page and os.path.exists(page)),
            "html_files_found": sorted(os.path.relpath(f, proj) for f in found),
            "final_text": (result or {}).get("result")}
    text = json.dumps(meta, indent=2).replace(proj, "<project>").replace(os.path.expanduser("~"), "<home>")
    with open(base + ".meta.json", "w") as f:
        f.write(text + "\n")
    shutil.rmtree(proj, ignore_errors=True)
    print(f'{case["name"]:24} {cond}-{n} {status} turns={meta["num_turns"]} skill={skill_calls} saved={meta["page_saved"]}',
          flush=True)
    return meta


def main():
    spec = json.load(open(sys.argv[1]))
    skill_dir, out_dir = sys.argv[2], sys.argv[3]
    runs = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    jobs = [(c, cond, n) for c in spec["evals"] for cond in c["conditions"] for n in range(1, runs + 1)]
    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(lambda j: run_case(*j, skill_dir, out_dir, spec["save_instruction"]), jobs))


if __name__ == "__main__":
    main()
