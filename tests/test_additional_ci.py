import unittest
import pathlib

class AdditionalCiTests(unittest.TestCase):
    def test_tox_envlist_exact(self):
        p = pathlib.Path('tox.ini')
        content = p.read_text()
        self.assertIn('py310', content)
        # ensure no unexpected versions present
        self.assertNotIn('py36', content)

    def test_github_matrix_has_windows(self):
        p = pathlib.Path('.github/workflows/test.yml')
        content = p.read_text()
        self.assertIn('windows-latest', content)
