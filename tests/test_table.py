import unittest

from src.mini_table import Table


class TableTests(unittest.TestCase):
    def test_add_row_and_get_string(self):
        table = Table()
        table.field_names = ["name", "age"]
        table.add_row(["Alice", 30])
        output = table.get_string()
        self.assertIn("name | age", output)
        self.assertIn("Alice | 30", output)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
