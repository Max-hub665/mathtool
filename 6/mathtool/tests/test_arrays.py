import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertCountEqual(values, original)
        self.assertEqual(len(values), len(original))

    def test_small_arrays(self):
        for original in ([], [7], [5, 5, 5]):
            with self.subTest(original=original):
                values = original[:]
                self.assertIsNone(shuffle(values, seed=1))
                self.assertEqual(values, original)

    def test_same_seed(self):
        first = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        second = first[:]
        shuffle(first, seed=1)
        shuffle(second, seed=1)
        self.assertEqual(first, second)
