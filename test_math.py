import unittest
from alexpwr import number_power_n

class TestNumberPowerN(unittest.TestCase):
    def test_positive_exponent(self):
        self.assertEqual(number_power_n(2, 3), 8)
        self.assertEqual(number_power_n(5, 2), 25)

    def test_negative_exponent(self):
        self.assertAlmostEqual(number_power_n(2, -2), 0.25)
        self.assertAlmostEqual(number_power_n(10, -1), 0.1)

    def test_zero_exponent(self):
        self.assertEqual(number_power_n(5, 0), 1)
        self.assertEqual(number_power_n(-3, 0), 1)

#  python3 -m unittest test_math.py <- I used this command in the terminal to run this test file.


