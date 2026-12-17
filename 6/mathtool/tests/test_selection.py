import unittest

from calc.selection import statistic


class StatisticTests(unittest.TestCase):
    def test_example(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(original[:], k, seed=1), expected)

    def test_duplicates(self):
        self.assertEqual(statistic([5, 2, 2, 9], 2, seed=1), 2)

    def test_invalid_rank(self):
        for k in (0, -1, 4, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)

    def test_empty(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks(self):
        examples = ([7], [2, 1], [1, 2, 3], [3, 2, 1],
                    [5, -1, 2, 2], [4, 4, 4], [2, 8, 1, 5, 3])
        for original in examples:
            expected = sorted(original)
            for k in range(1, len(original) + 1):
                for seed in (0, 1, 42):
                    with self.subTest(original=original, k=k, seed=seed):
                        values = original[:]
                        self.assertEqual(statistic(values, k, seed), expected[k - 1])
                        self.assertEqual(sorted(values), expected)
