"""Real-install trigger test for the goal-first-design skill.

For each query and run: make a fresh temp project, copy the skill into
<project>/.claude/skills/goal-first-design, run `claude -p <query>` there, and
read the stream-json output. A run is "triggered" if Claude makes a Skill tool
call naming goal-first-design.

Only project settings are loaded (--setting-sources project,local), so a copy
of the skill installed in ~/.claude/skills cannot leak into the test.

A run is inconclusive (left out of the rate) if it timed out or ended in an
error before any Skill call. Hitting --max-turns without a Skill call counts as
a conclusive "not triggered" and is flagged in the output.

A query passes only if it has at least 2 conclusive runs and every conclusive
run matches the expectation.

Usage: python3 trigger_test.py <trigger-evals.json> <skill dir> <out.json> [runs]
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

MODEL = "claude-opus-5-5"
MAX_TURNS = 6
WORKERS = 6
TIMEOUT_S = 600
SKILL = "goal-first-design"


def parse_stream(text):
    """Return (skill_calls, skill_reads, init_has_skill, result_event) from stream-json text."""
    skill_calls, skill_reads, init_has_skill, result = [], 0, None, None
    for line in text.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            init_has_skill = SKILL in (e.get("skills") or [])
        elif e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") != "tool_use":
                    continue
                if c["name"] == "Skill":
                    skill_calls.append(c["input"].get("skill"))
                elif c["name"] == "Read" and f"{SKILL}/SKILL.md" in json.dumps(c["input"]):
                    skill_reads += 1
        elif e.get("type") == "result":
            result = e
    return skill_calls, skill_reads, init_has_skill, result


def one_run(query, skill_dir):
    proj = tempfile.mkdtemp(prefix="proj-")
    shutil.copytree(skill_dir, os.path.join(proj, ".claude", "skills", SKILL))
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    cmd = ["claude", "-p", query, "--model", MODEL, "--output-format", "stream-json", "--verbose",
           "--max-turns", str(MAX_TURNS), "--setting-sources", "project,local", "--no-session-persistence"]
    status = "ok"
    try:
        p = subprocess.run(cmd, cwd=proj, env=env, capture_output=True, text=True, timeout=TIMEOUT_S)
        out = p.stdout
    except subprocess.TimeoutExpired as ex:
        status = "timeout"
        out = ex.stdout or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
    finally:
        shutil.rmtree(proj, ignore_errors=True)
    calls, reads, init_has_skill, result = parse_stream(out)
    triggered = any(c and c.startswith(SKILL) for c in calls)
    if status == "ok":
        if result is None:
            status = "error"
        elif result.get("subtype") == "error_max_turns":
            status = "max_turns"
        elif result.get("is_error"):
            status = "error"
    # A Skill call seen before a timeout or error still settles the run.
    conclusive = triggered or status in ("ok", "max_turns")
    return {"triggered": triggered, "conclusive": conclusive, "status": status,
            "skills_called": calls, "reads_of_skill_md": reads,
            "skill_listed_at_start": init_has_skill,
            "num_turns": result.get("num_turns") if result else None}


def main():
    evals = json.load(open(sys.argv[1]))
    skill_dir, out_path = sys.argv[2], sys.argv[3]
    runs = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    jobs = [(i, r) for i in range(len(evals)) for r in range(runs)]
    with ThreadPoolExecutor(WORKERS) as ex:
        done = list(ex.map(lambda j: (j, one_run(evals[j[0]]["query"], skill_dir)), jobs))

    results = []
    for i, ev in enumerate(evals):
        rs = [r for (j, r) in done if j[0] == i]
        conc = [r for r in rs if r["conclusive"]]
        trig = sum(r["triggered"] for r in conc)
        ok = len(conc) >= 2 and all(r["triggered"] == ev["should_trigger"] for r in conc)
        results.append({**ev, "triggered": trig, "conclusive": len(conc),
                        "inconclusive": len(rs) - len(conc), "pass": ok, "runs": rs})

    report = {"model": MODEL, "max_turns": MAX_TURNS, "runs_per_query": runs,
              "timeout_s": TIMEOUT_S, "setting_sources": "project,local",
              "passed": sum(r["pass"] for r in results), "total": len(results), "results": results}
    # No local absolute paths in the saved file.
    text = json.dumps(report, indent=2)
    for p in (os.path.abspath(skill_dir), tempfile.gettempdir(), os.path.expanduser("~")):
        text = text.replace(p, "<local>")
    with open(out_path, "w") as f:
        f.write(text + "\n")

    for r in results:
        print("PASS" if r["pass"] else "FAIL", f'{r["triggered"]}/{r["conclusive"]}',
              f'inconclusive={r["inconclusive"]}', "expected", r["should_trigger"], r["query"][:70])
    print(f'{report["passed"]}/{report["total"]} queries passed')


if __name__ == "__main__":
    main()
