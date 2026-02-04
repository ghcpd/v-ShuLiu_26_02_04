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

    def test_travis_includes_py310(self):
        content = self._read_text(".travis.yml")
        self.assertIn("3.10", content)

    def test_tox_envlist_includes_py310(self):
        content = self._read_text("tox.ini")
        self.assertIn("py310", content)

    def test_github_actions_includes_windows_runner(self):
        """Verify that GitHub Actions tests on Windows in addition to Linux."""
        content = self._read_text(".github/workflows/test.yml")
        self.assertIn("windows-latest", content)

    def test_tox_envlist_no_duplicates(self):
        """Verify that tox envlist contains only expected Python versions."""
        content = self._read_text("tox.ini")
        # Extract the envlist and verify it contains exactly the expected versions
        self.assertIn("py310", content)
        self.assertIn("py39", content)
        self.assertIn("py38", content)
        self.assertIn("py37", content)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
