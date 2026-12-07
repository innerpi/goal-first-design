"""Real-install trigger test: skill copied into <proj>/.claude/skills, one claude -p run per query.
Triggered = a Skill tool call naming goal-first-design within the first few turns."""
import json, os, subprocess, sys, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor
evals = json.load(open(sys.argv[1])); skill = sys.argv[2]; out = sys.argv[3]; runs = int(sys.argv[4]) if len(sys.argv) > 4 else 1
def one(q):
    d = tempfile.mkdtemp(prefix="gfd-trig-")
    os.makedirs(f"{d}/.claude/skills"); shutil.copytree(skill, f"{d}/.claude/skills/goal-first-design")
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    skills_called = []
    try:
        p = subprocess.run(["claude", "-p", q, "--model", "claude-opus-5-5", "--output-format", "stream-json", "--verbose", "--max-turns", "3"],
                           cwd=d, env=env, capture_output=True, text=True, timeout=240)
        for line in p.stdout.splitlines():
            try: e = json.loads(line)
            except Exception: continue
            if e.get("type") == "assistant":
                for c in e["message"]["content"]:
                    if c.get("type") == "tool_use" and c["name"] == "Skill":
                        skills_called.append(c["input"].get("skill"))
                    if c.get("type") == "tool_use" and c["name"] == "Read" and "goal-first-design/SKILL.md" in json.dumps(c["input"]):
                        skills_called.append("goal-first-design(read)")
    except subprocess.TimeoutExpired:
        skills_called.append("TIMEOUT")
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return skills_called
jobs = [(i, r) for i in range(len(evals)) for r in range(runs)]
with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(lambda j: (j, one(evals[j[0]]["query"])), jobs))
results = []
for i, ev in enumerate(evals):
    calls = [c for (j, c) in res if j[0] == i]
    trig = sum(any(s and s.startswith("goal-first-design") for s in c) for c in calls)
    rate = trig / len(calls)
    results.append({**ev, "triggers": trig, "runs": len(calls), "skills_called": calls,
                    "pass": (rate >= 0.5) == ev["should_trigger"]})
json.dump({"results": results, "passed": sum(r["pass"] for r in results), "total": len(results)}, open(out, "w"), indent=2)
for r in results:
    print("PASS" if r["pass"] else "FAIL", f'{r["triggers"]}/{r["runs"]}', "expected" , r["should_trigger"], r["query"][:70], r["skills_called"])
