import unittest

from app.spread import spread


class SpreadTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(spread([]))

    def test_spread_of_items(self):
        self.assertEqual(spread([3, 1, 4, 1, 5]), 4)


if __name__ == "__main__":
    unittest.main()
