import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def test_methods(self):
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in ([3, -1, 3, 1], [7], [-2, 1, 3], [3, 1, -2]):
                    with self.subTest(method=name, descending=descending, original=original):
                        values = original[:]
                        self.assertIsNone(method(values, descending))
                        self.assertEqual(values, sorted(original, reverse=descending))
