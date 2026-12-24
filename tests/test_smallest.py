import unittest

from app.smallest import smallest


class SmallestTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(smallest([]))

    def test_returns_smallest_item(self):
        self.assertEqual(smallest([3, 1, 2]), 1)


if __name__ == "__main__":
    unittest.main()
