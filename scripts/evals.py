#!/usr/bin/env python3
"""Ask Claude Code each case, read-only, and check the answer against its patterns."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def failures(case: dict, answer: str) -> list[str]:
    flags = re.IGNORECASE
    missing = [f"missing {p}" for p in case["must"] if not re.search(p, answer, flags)]
    return missing + [f"forbidden {p}" for p in case["must_not"] if re.search(p, answer, flags)]


def ask(prompt: str) -> str:
    run = subprocess.run(["claude", "-p", prompt, "--allowedTools", "Read,Glob,Grep"],
                         cwd=ROOT, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
    if run.returncode:
        sys.exit(f"claude failed: {(run.stdout + run.stderr).strip()}")
    return run.stdout.strip()


if __name__ == "__main__":
    cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
    failed = 0
    for case in cases:
        answer = ask(case["prompt"])
        wrong = failures(case, answer)
        failed += bool(wrong)
        print(f"{'FAIL' if wrong else 'pass'}  {case['id']}" + (f"  {wrong}: {answer[:200]}" if wrong else ""))
    print(f"{len(cases) - failed}/{len(cases)} passed")
    sys.exit(1 if failed else 0)
