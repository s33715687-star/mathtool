import unittest

from calc.arrays import binary_search


class BinarySearchTests(unittest.TestCase):
    def test_found(self):
        values = [-5, 0, 2, 2, 9]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_not_found(self):
        for target in (-6, 1, 10):
            with self.subTest(target=target):
                self.assertIsNone(binary_search([-5, 0, 2, 2, 9], target))


if __name__ == "__main__":
    unittest.main()
