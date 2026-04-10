"""Unit tests for string utility functions in sample.py."""

import unittest
from sample import is_palindrome, word_count


class TestIsPalindrome(unittest.TestCase):

    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_palindrome_with_spaces(self):
        self.assertTrue(is_palindrome("nurses run"))

    def test_palindrome_mixed_case(self):
        self.assertTrue(is_palindrome("Madam"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    def test_single_character(self):
        self.assertTrue(is_palindrome("a"))

    def test_empty_string(self):
        self.assertTrue(is_palindrome(""))

    def test_palindrome_sentence(self):
        self.assertTrue(is_palindrome("was it a car or a cat i saw"))


class TestWordCount(unittest.TestCase):

    def test_simple_sentence(self):
        result = word_count("hello world hello")
        self.assertEqual(result, {"hello": 2, "world": 1})

    def test_single_word(self):
        result = word_count("python")
        self.assertEqual(result, {"python": 1})

    def test_empty_string(self):
        result = word_count("")
        self.assertEqual(result, {})

    def test_case_insensitive(self):
        result = word_count("Hello hello HELLO")
        self.assertEqual(result, {"hello": 3})

    def test_multiple_words(self):
        result = word_count("the cat sat on the mat")
        self.assertEqual(result["the"], 2)
        self.assertEqual(result["cat"], 1)
        self.assertEqual(result["mat"], 1)


if __name__ == "__main__":
    unittest.main()
