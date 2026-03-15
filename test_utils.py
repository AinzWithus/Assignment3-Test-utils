# This file contains unit tests for utils.py
# The tests demonstrate Python equivalents of Jest matchers.

import unittest
from utils import *
from datetime import datetime


class TestUtils(unittest.TestCase):


    # 1. EXACT EQUALITY MATCHERS
   # assertEqual, assertDictEqual, assertListEqual, assertIs
   

    def test_sum_numbers_equal(self):
        # Equivalent of Jest toBe
        self.assertEqual(sum_numbers(2, 2), 4)

    def test_sum_numbers_identity(self):
        # Equivalent of Jest toBe (identity comparison)
        self.assertIs(sum_numbers(2, 2), 4)

    def test_create_user_dict_equal(self):
        # Equivalent of Jest toEqual
        user = create_user("Withus", 30)

        expected = {
            "name": "Withus",
            "age": 30,
            "created_at": user["created_at"]  # match dynamic date
        }

        self.assertDictEqual(user, expected)

    def test_list_strict_equal(self):
        # Equivalent of Jest toStrictEqual
        list1 = [1, 2, 3]
        list2 = [1, 2, 3]

        self.assertListEqual(list1, list2)

    # Example failing test (difference in list)
    @unittest.expectedFailure
    def test_list_strict_fail(self):
        list1 = [1, 2, 3]
        list2 = [1, 2]

        self.assertListEqual(list1, list2)

    # 2. NEGATION MATCHERS
   
    # assertNotEqual, assertIsNot, assertNotIn
 

    def test_not_equal(self):
        self.assertNotEqual(sum_numbers(1, 1), 3)

    def test_is_not(self):
        self.assertIsNot(None, 0)

    def test_not_in_string(self):
        self.assertNotIn("z", "apple")

    # Failing example
    @unittest.expectedFailure
    def test_not_in_fail(self):
        self.assertNotIn("a", "apple")


    # 3. TRUTHINESS MATCHERS

    #  assertIsNone, assertIsNotNone, assertTrue, assertFalse
 

    def test_is_none(self):
        value = None
        self.assertIsNone(value)

    def test_is_not_none(self):
        user = create_user("withus", 25)
        self.assertIsNotNone(user)

    def test_truthy(self):
        # find_in_list should return True
        self.assertTrue(find_in_list([1, 2, 3], 2))

    def test_falsy(self):
        self.assertFalse(find_in_list([1, 2, 3], 4))

    # failing case
    @unittest.expectedFailure
    def test_truthy_fail(self):
        self.assertTrue(find_in_list([1, 2, 3], 5))

 
    # 4. NUMBER MATCHERS
   
    #  assertGreater, assertLessEqual, assertAlmostEqual
   
    def test_greater_than(self):
        self.assertGreater(sum_numbers(2, 3), 4)

    def test_less_equal(self):
        self.assertLessEqual(approximate_division(10, 2), 5)

    def test_almost_equal(self):
        # floating point comparison
        self.assertAlmostEqual(approximate_division(0.3, 0.1), 3.0, places=5)

    # failing case
    @unittest.expectedFailure
    def test_greater_fail(self):
        self.assertGreater(2, 10)

 
    # 5. STRING MATCHERS
    # assertRegex, assertNotRegex
   

    def test_regex_match(self):
        self.assertRegex("Hello World", r"World")

    def test_regex_not_match(self):
        self.assertNotRegex("Hello World", r"Python")

    # failing case
    @unittest.expectedFailure
    def test_regex_fail(self):
        self.assertRegex("Hello World", r"Python")

   
    # 6. ARRAYS / ITERABLES
   
    # Python: assertIn, assertNotIn
 

    def test_value_in_list(self):
        users = ["Withus", "Ana", "Arinda"]
        self.assertIn("Ana", users)

    def test_value_not_in_list(self):
        users = ["Withus", "Ana", "Arinda"]
        self.assertNotIn("David", users)

    # failing case
    @unittest.expectedFailure
    def test_contain_fail(self):
        users = ["Withus", "Ana", "Arinda"]
        self.assertIn("David", users)


    # 7. EXCEPTION MATCHERS
 
   # assertRaises
  

    def test_parse_json_exception(self):
        with self.assertRaises(ValueError):
            parse_json(None)

    def test_parse_json_exception_message(self):
        with self.assertRaisesRegex(ValueError, "No JSON string provided"):
            parse_json("")

    # failing example
    @unittest.expectedFailure
    def test_exception_fail(self):
        with self.assertRaises(ValueError):
            parse_json('{"valid": true}')


# Run tests
if __name__ == "__main__":
    unittest.main()