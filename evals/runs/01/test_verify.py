import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class Checks(unittest.TestCase):
    def test_control_and_corruptions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "trial"
            shutil.copytree(Path(__file__).resolve().parent, root)
            def run():
                return subprocess.run([sys.executable, str(root / "verify.py")], capture_output=True)
            self.assertEqual(run().returncode, 0)
            for name, old, new in [
                ("inputs/S1w.txt", "Job Search", "Changed"),
                ("inputs/A2b.txt", "Larch", "Changed"),
                ("grading.json", "FPPPP", "PPPPP"),
                ("raw/T1.md", "job-search", "none"),
                ("raw/A1b.md", "## CV", "word " * 351),
                ("source/skills/job-search/SKILL.md", "Job Search", "Changed")
            ]:
                with self.subTest(name=name):
                    path = root / name
                    original = path.read_text()
                    path.write_text(original.replace(old, new, 1))
                    self.assertNotEqual(run().returncode, 0)
                    path.write_text(original)

if __name__ == "__main__":
    unittest.main()
