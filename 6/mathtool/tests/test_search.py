import unittest

from calc.arrays import binary_search


class SearchTests(unittest.TestCase):
    def test_found(self):
        values = [-5, 2, 2, 8]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_first_index(self):
        self.assertEqual(binary_search([1, 2, 3], 1), 0)

    def test_missing(self):
        self.assertIsNone(binary_search([1, 2, 3], 4))
