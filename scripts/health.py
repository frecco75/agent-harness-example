#!/usr/bin/env python3
"""Static checks of the harness: relative links resolve, every role is complete, eval cases compile."""
import json
import re
import sys
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)")


def problems(root: Path) -> list[str]:
    found = []
    for doc in sorted(root.rglob("*.md")):
        for target in LINK.findall(doc.read_text(encoding="utf-8")):
            if "://" not in target and not (doc.parent / target).exists():
                found.append(f"{doc.relative_to(root)}: broken link {target}")
    for role in sorted(root.glob(".claude/agents/*.md")):
        parts = role.read_text(encoding="utf-8").split("---")
        header = parts[1] if len(parts) > 2 else ""
        for key in ("name", "description", "tools"):
            if not re.search(rf"^{key}: \S", header, re.M):
                found.append(f"{role.relative_to(root)}: missing {key}")
    cases = root / "evals" / "cases.json"
    if cases.exists():
        for case in json.loads(cases.read_text(encoding="utf-8")):
            for pattern in case["must"] + case["must_not"]:
                try:
                    re.compile(pattern)
                except re.error as error:
                    found.append(f"evals/cases.json: {case['id']}: {error}")
    return found


if __name__ == "__main__":
    issues = problems(Path(__file__).resolve().parent.parent)
    print("\n".join(issues) or "harness healthy")
    sys.exit(1 if issues else 0)
