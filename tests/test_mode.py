import unittest

from app.mode import mode


class ModeTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(mode([]))

    def test_returns_most_common_item(self):
        self.assertEqual(mode([1, 2, 2, 3]), 2)


if __name__ == "__main__":
    unittest.main()
