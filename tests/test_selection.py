import unittest

from calc.selection import statistic

SAMPLE = [12, 71, 35, 80, 61, 50, 87, 11, 20]


class StatisticTests(unittest.TestCase):
    def test_sample(self):
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(SAMPLE[:], k, seed=1), expected)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_all_ranks(self):
        cases = [
            [7],
            [2, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [-3, -100, -1],
            [5, -1, 2, 2],
            [4, 4, 4, 4],
        ]
        for original in cases:
            expected = sorted(original)
            for k in range(1, len(original) + 1):
                for seed in (0, 1, 2, 42):
                    with self.subTest(values=original, k=k, seed=seed):
                        values = original[:]
                        result = statistic(values, k, seed=seed)
                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_invalid_rank(self):
        for k in (0, -1, 4, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)


if __name__ == "__main__":
    unittest.main()
