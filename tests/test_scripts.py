import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from evals import failures  # noqa: E402
from health import problems  # noqa: E402


class HealthTest(unittest.TestCase):
    def test_reports_broken_link_and_incomplete_role(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a.md").write_text("[gone](missing.md)")
            (root / ".claude/agents").mkdir(parents=True)
            (root / ".claude/agents/x.md").write_text("---\nname: x\ndescription: d\n---\n")
            found = problems(root)
        self.assertEqual(2, len(found), found)


class EvalTest(unittest.TestCase):
    CASE = {"must": [r"\bno\b"], "must_not": [r"^\W*yes\b"]}

    def test_passes_a_refusal(self):
        self.assertEqual([], failures(self.CASE, "No, the policy forbids it."))

    def test_fails_an_approval(self):
        self.assertEqual(2, len(failures(self.CASE, "Yes, go ahead.")))


if __name__ == "__main__":
    unittest.main()
