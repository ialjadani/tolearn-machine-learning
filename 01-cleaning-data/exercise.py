"""Lesson 01 exercise: clean rows and remove duplicates."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console

ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def clean_row(row):
    """Take a dict with string keys "name", "age", "city" and return a NEW dict:
    - "name": text with spaces removed at both ends.
    - "age": an int. Arabic digits (like "٢٥") must become 25. Spaces are ignored.
      Empty or not a whole number (like "abc") becomes None.
    - "city": text with spaces removed at both ends; empty becomes None.
    Do not change the original dict."""
    # TODO
    raise NotImplementedError


def remove_duplicates(rows):
    """Take a list of (already cleaned) dicts and return a NEW list without
    duplicates. Two rows are duplicates when name, age and city are all equal.
    Keep the first occurrence and keep the original order."""
    # TODO
    raise NotImplementedError
