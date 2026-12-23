import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def test_all_methods(self):
        cases = [
            [7],
            [2, 1],
            [24, -76, 81, 43, -5],
            [3, 1, 3, 1, 2],
            [4, 4, 4],
            [-100, 0, 100],
            [100, 0, -100],
        ]
        for name, method in METHODS.items():
            for original in cases:
                for descending in (False, True):
                    with self.subTest(method=name, values=original, descending=descending):
                        values = original[:]
                        result = method(values, descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))


if __name__ == "__main__":
    unittest.main()
