"""Tests for app.median.

Run from the repository root with either:
    python -m pytest
    python -m unittest discover -s tests -t .
"""
import unittest

from app.median import median


class MedianTest(unittest.TestCase):
    def test_empty_list_returns_zero(self):
        self.assertEqual(median([]), 0)

    def test_single_item(self):
        self.assertEqual(median([7]), 7)

    def test_odd_length_unsorted(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_even_length_returns_upper_middle(self):
        # Existing behavior: picks the element at index len // 2 after sorting.
        self.assertEqual(median([4, 1, 3, 2]), 3)


if __name__ == "__main__":
    unittest.main()
