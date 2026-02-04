import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CiConfigTests(unittest.TestCase):
    """Self-check tests for CI configuration.

    These tests are intentionally failing in the baseline version,
    because Python 3.10 has not been wired up everywhere yet.
    """

    def _read_text(self, relative):
        path = ROOT / relative
        self.assertTrue(path.is_file(), f"Expected config file to exist: {relative}")
        return path.read_text(encoding="utf-8")

    def test_github_actions_includes_py310(self):
        content = self._read_text(".github/workflows/test.yml")
        # We expect the matrix to contain 3.10, but in the baseline it does not.
        self.assertIn("3.10", content)

    def test_github_actions_includes_windows(self):
        content = self._read_text(".github/workflows/test.yml")
        # Ensure we still test on Windows runners as well
        self.assertIn("windows-latest", content)

    def test_travis_includes_py310(self):
        content = self._read_text(".travis.yml")
        self.assertIn("3.10", content)

    def test_tox_envlist_includes_py310(self):
        content = self._read_text("tox.ini")
        self.assertIn("py310", content)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
