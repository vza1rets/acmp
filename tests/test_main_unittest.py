import unittest
from main import count_positions


class TestTerroristBase(unittest.TestCase):

    def test_example1(self):
        base = ["#.", ".#"]
        desert = ["##.", "###", ".##"]
        result = count_positions(base, desert)
        self.assertEqual(result, 4)

    def test_example2(self):
        base = ["#"]
        desert = ["#", "#", "#"]
        result = count_positions(base, desert)
        self.assertEqual(result, 3)

    def test_example3(self):
        base = ["#"]
        desert = ["."]
        result = count_positions(base, desert)
        self.assertEqual(result, 0)

    def test_example4(self):
        base = [".."]
        desert = ["##"]
        result = count_positions(base, desert)
        self.assertEqual(result, 1)

    def test_example5(self):
        base = ["##", "##"]
        desert = ["####", "####", "####"]
        result = count_positions(base, desert)
        self.assertEqual(result, 6)


if __name__ == '__main__':
    unittest.main()