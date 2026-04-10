"""Unit tests for advanced math functions in sample.py."""

import unittest
from sample import factorial, is_prime, fibonacci


class TestFactorial(unittest.TestCase):

    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_factorial_one(self):
        self.assertEqual(factorial(1), 1)

    def test_factorial_five(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_ten(self):
        self.assertEqual(factorial(10), 3628800)

    def test_factorial_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_factorial_float_raises(self):
        with self.assertRaises(ValueError):
            factorial(3.5)

    def test_factorial_string_raises(self):
        with self.assertRaises(ValueError):
            factorial("5")


class TestIsPrime(unittest.TestCase):

    def test_prime_two(self):
        self.assertTrue(is_prime(2))

    def test_prime_three(self):
        self.assertTrue(is_prime(3))

    def test_prime_seventeen(self):
        self.assertTrue(is_prime(17))

    def test_prime_large(self):
        self.assertTrue(is_prime(97))

    def test_not_prime_one(self):
        self.assertFalse(is_prime(1))

    def test_not_prime_zero(self):
        self.assertFalse(is_prime(0))

    def test_not_prime_negative(self):
        self.assertFalse(is_prime(-5))

    def test_not_prime_four(self):
        self.assertFalse(is_prime(4))

    def test_not_prime_composite(self):
        self.assertFalse(is_prime(100))


class TestFibonacci(unittest.TestCase):

    def test_fibonacci_zero(self):
        self.assertEqual(fibonacci(0), [])

    def test_fibonacci_one(self):
        self.assertEqual(fibonacci(1), [0])

    def test_fibonacci_two(self):
        self.assertEqual(fibonacci(2), [0, 1])

    def test_fibonacci_eight(self):
        self.assertEqual(fibonacci(8), [0, 1, 1, 2, 3, 5, 8, 13])

    def test_fibonacci_negative_raises(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_fibonacci_float_raises(self):
        with self.assertRaises(ValueError):
            fibonacci(3.5)


if __name__ == "__main__":
    unittest.main()
