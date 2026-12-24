import unittest

from app.largest import largest


class LargestTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(largest([]))

    def test_single_item(self):
        self.assertEqual(largest([7]), 7)

    def test_returns_largest_of_unsorted_items(self):
        self.assertEqual(largest([3, 9, 1, 4]), 9)

    def test_negative_numbers(self):
        self.assertEqual(largest([-5, -2, -9]), -2)

    def test_duplicates(self):
        self.assertEqual(largest([2, 8, 8, 1]), 8)

    def test_strings(self):
        self.assertEqual(largest(["pear", "apple", "zucchini"]), "zucchini")

    def test_does_not_mutate_input(self):
        items = [3, 1, 2]
        largest(items)
        self.assertEqual(items, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
