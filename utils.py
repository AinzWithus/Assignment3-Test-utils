# This module contains  utility functions that will be tested
# using Python's unittest framework.

import json
from datetime import datetime


# Function to add two numbers
def sum_numbers(a, b):
    return a + b


# Function to create a user dictionary
def create_user(name, age):
    return {
        "name": name,
        "age": age,
        "created_at": datetime.now()
    }


# Function to filter users who are adults (age >= 18)
def filter_adults(users):
    return [user for user in users if user["age"] >= 18]


# Function to check if a value exists in a list
def find_in_list(lst, value):
    return value in lst


# Function to parse JSON string into Python dictionary
def parse_json(json_string):
    if not json_string:
        raise ValueError("No JSON string provided")
    return json.loads(json_string)


# Function that performs division (used for floating point tests)
def approximate_division(a, b):
    return a / b