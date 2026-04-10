"""Unit tests for conversion and list utility functions in sample.py."""

import unittest
from sample import celsius_to_fahrenheit, fahrenheit_to_celsius, flatten_list


class TestCelsiusToFahrenheit(unittest.TestCase):

    def test_freezing_point(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)

    def test_boiling_point(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_body_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6)

    def test_negative_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40)

    def test_room_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(25), 77)


class TestFahrenheitToCelsius(unittest.TestCase):

    def test_freezing_point(self):
        self.assertEqual(fahrenheit_to_celsius(32), 0)

    def test_boiling_point(self):
        self.assertEqual(fahrenheit_to_celsius(212), 100)

    def test_body_temperature(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(98.6), 37, places=1)

    def test_negative_temperature(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(-40), -40)

    def test_roundtrip_conversion(self):
        original = 25
        converted = fahrenheit_to_celsius(celsius_to_fahrenheit(original))
        self.assertAlmostEqual(converted, original)


class TestFlattenList(unittest.TestCase):

    def test_flat_list(self):
        self.assertEqual(flatten_list([1, 2, 3]), [1, 2, 3])

    def test_nested_one_level(self):
        self.assertEqual(flatten_list([1, [2, 3], 4]), [1, 2, 3, 4])

    def test_deeply_nested(self):
        self.assertEqual(flatten_list([1, [2, [3, [4]]]]), [1, 2, 3, 4])

    def test_empty_list(self):
        self.assertEqual(flatten_list([]), [])

    def test_empty_nested_lists(self):
        self.assertEqual(flatten_list([[], [[], []]]), [])

    def test_mixed_types(self):
        self.assertEqual(flatten_list([1, ["a", [True, [2.5]]]]), [1, "a", True, 2.5])

    def test_all_nested(self):
        self.assertEqual(flatten_list([[1], [2], [3]]), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
