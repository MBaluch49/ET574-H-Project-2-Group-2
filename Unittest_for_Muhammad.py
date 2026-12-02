import unittest
from Muhammad import custom_sin, custom_factorial


class TestMathFunctions(unittest.TestCase):

    # Test 1: Sine of zero should be zero
    def test_custom_sin(self):
        self.assertAlmostEqual(custom_sin(0), 0)

    # Test 2: Factorial of 5 should equal 120
    def test_factorial(self):
        self.assertEqual(custom_factorial(5), 120)

    # Test 3: Negative factorial should raise a ValueError
    def test_negative_factorial(self):
        with self.assertRaises(ValueError):
            custom_factorial(-3)


if __name__ == "__main__":
    unittest.main()