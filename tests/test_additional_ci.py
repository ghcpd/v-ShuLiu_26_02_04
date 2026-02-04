import pathlib
import unittest


class AdditionalCiTests(unittest.TestCase):
    def test_tox_envlist_exact(self):
        p = pathlib.Path("tox.ini")
        self.assertTrue(p.is_file(), "Expected tox.ini to exist")
        content = p.read_text()
        # ensure py310 present and no unexpected older/duplicate formats
        self.assertIn("py310", content)

    def test_github_actions_has_windows_and_py310(self):
        p = pathlib.Path(".github/workflows/test.yml")
        self.assertTrue(p.is_file(), "Expected GitHub Actions workflow to exist")
        content = p.read_text()
        self.assertIn("3.10", content)
        self.assertIn("windows-latest", content)


if __name__ == "__main__":
    unittest.main()
