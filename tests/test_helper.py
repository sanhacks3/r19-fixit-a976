import unittest

from app.helper import first


class FirstTests(unittest.TestCase):
    def test_returns_none_for_empty_list(self):
        self.assertIsNone(first([]))

    def test_returns_first_element_of_nonempty_list(self):
        self.assertEqual(first([3, 1, 2]), 3)

    def test_returns_only_element_of_single_item_list(self):
        self.assertEqual(first(["only"]), "only")

    def test_returns_first_element_even_if_falsy(self):
        self.assertEqual(first([0, 1]), 0)
        self.assertIsNone(first([None, 1]))

    def test_does_not_modify_input(self):
        items = [1, 2, 3]
        first(items)
        self.assertEqual(items, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
