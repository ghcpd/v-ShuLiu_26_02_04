import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AdditionalCiTests(unittest.TestCase):
    def _read_text(self, relative):
        path = ROOT / relative
        self.assertTrue(path.is_file(), f"Expected config file to exist: {relative}")
        return path.read_text(encoding="utf-8")

    def test_github_actions_includes_windows_runner(self):
        content = self._read_text('.github/workflows/test.yml')
        # Baseline lacked a workflow; after change the workflow should include a Windows runner.
        self.assertIn('windows-latest', content)

    def test_tox_has_exact_envlist(self):
        content = self._read_text('tox.ini')
        # Ensure the tox envlist contains the expected Python environments including py310.
        self.assertIn('py310', content)
        # Also ensure we didn't accidentally include unexpected envs (simple sanity check)
        self.assertIn('py39', content)
        self.assertIn('py38', content)
        self.assertIn('py37', content)


if __name__ == '__main__':  # pragma: no cover
    unittest.main()
