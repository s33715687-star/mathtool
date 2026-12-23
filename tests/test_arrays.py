import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        for original in ([], [7], [3, 3, 3], [2, 2, -1, 5]):
            with self.subTest(values=original):
                values = original[:]
                result = shuffle(values, seed=1)
                self.assertIsNone(result)
                self.assertEqual(len(values), len(original))
                self.assertEqual(sorted(values), sorted(original))

    def test_same_seed(self):
        first = list(range(20))
        second = list(range(20))
        shuffle(first, seed=5)
        shuffle(second, seed=5)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
