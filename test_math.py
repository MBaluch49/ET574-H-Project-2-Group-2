import unittest
from alexpwr import number_power_n
from math_function import compound_interest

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
'''
testing compound_interest function 
''' 
class TestCompoundInterest(unittest.TestCase):

    # Test 1: Normal compound interest calculation
    def test_normal_calculation(self):
        self.assertEqual(compound_interest(1000, 5, 2, 1), 1102.5)

    # Test 2: Zero interest rate
    def test_zero_interest(self):
        self.assertEqual(compound_interest(1000, 0, 2, 1), 1000)

    # Test 3: Invalid compounding frequency
    def test_invalid_compounding_frequency(self):
        with self.assertRaises(ValueError):
            compound_interest(1000, 5, 2, 0)
#  python3 -m unittest test_math.py -v <- command was used in the terminal to run test

'''
testing in main
'''
if __name__ == "__main__":
    unittest.main()
