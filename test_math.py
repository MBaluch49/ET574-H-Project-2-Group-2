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
import unittest
from math_function import custom_sin, PI
from math_function import custom_factorial

class sinTesting(unittest.TestCase):
    #----sin----
    # test if math.sin() return expected values\
    # i.e. math.sin(0) = 0.0, math.sin(pi/6) = 0.5, ... math.sin(pi) = 0.0
    def test_sin_basic(self):
        self.assertAlmostEqual(custom_sin(0), 0.0)
        self.assertAlmostEqual(custom_sin( PI  / 6), 0.5)
        self.assertAlmostEqual(custom_sin( PI / 2), 1.0)
        self.assertAlmostEqual(custom_sin(PI), 0.0)
        self.assertAlmostEqual(custom_sin( 3* PI / 2), -1.0) 
  
    def test_sin_invalid(self):
        # TypeError : passing non-numeric types (string, None, lists)
        with self.assertRaises(TypeError):
            custom_sin("90")
        with self.assertRaises(TypeError):
            custom_sin(None)
        with self.assertRaises(TypeError):
            custom_sin([1,2])

        #ValueError passing infinity (valid float type, but invalid  math domain)
        with self.assertRaises(ValueError):
            custom_sin(float('inf'))
        with self.assertRaises(ValueError):
            custom_sin(float('-inf'))
        # test if sine mathematical properties hold: sin (-x) = -sin(x) and sin (x + 2*pi) = sin(x)
    def test_sin_properties(self):
        # odd function symmetry : sin(-x) == -sin(x)
        self.assertAlmostEqual(custom_sin(- PI / 6), -custom_sin( PI / 6))
        self.assertAlmostEqual(custom_sin(-PI / 2), -custom_sin(PI / 2))

        # Periodicity : adding 2*PI returns the same value 
        self.assertAlmostEqual(custom_sin(PI / 4 + 2 * PI), custom_sin( PI / 4))
    # ----- factorial -----
    # test if factorial() return expected values using subTest
    def test_factorial_basic(self):
            test_cases =  [
                (0, 1),
                (1, 1),
                (2, 2),
                (3, 6),
                (4, 24), 
                (5, 120),
             ]
            for n, expected in test_cases:
                with self.subTest(n=n):
                    self.assertEqual(custom_factorial(n), expected)
    # test if math.factorial() raises ValueError and TypeError for bad input
        # test if custom_factorial() raises ValueError and TypeError for bad input
    def test_factorial_invalid(self):
        # ValueError: passing negative integers
        with self.assertRaises(ValueError):
            custom_factorial(-1)
        with self.assertRaises(ValueError):
            custom_factorial(-5)

        # TypeError: passing non-integers (floats, strings, None, booleans)
        with self.assertRaises(TypeError):
            custom_factorial(4.5)
        with self.assertRaises(TypeError):
            custom_factorial("5")
        with self.assertRaises(TypeError):
            custom_factorial(None)
        with self.assertRaises(TypeError):
            custom_factorial(True)

            # test if factorial mathematical properties hold: n! = n * (n - 1)! and n! // (n - 1)! = n
    def test_factorial_properties(self):
        # recursive property: n! == n * (n - 1)!
        self.assertEqual(custom_factorial(5), 5 * custom_factorial(4))
        self.assertEqual(custom_factorial(7), 7 * custom_factorial(6))

        # ratio property: n! // (n - 1)! == n
        self.assertEqual(custom_factorial(6) // custom_factorial(5), 6)
        self.assertEqual(custom_factorial(10) // custom_factorial(9), 10)
'''
testing in main
'''
if __name__ == "__main__":
    unittest.main()
