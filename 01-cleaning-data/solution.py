"""Lesson 01 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console

ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def clean_row(row):
    age_text = row["age"].strip().translate(ARABIC_DIGITS)
    return {
        "name": row["name"].strip(),
        "age": int(age_text) if age_text.isdecimal() else None,
        "city": row["city"].strip() or None,
    }


def remove_duplicates(rows):
    seen = set()
    result = []
    for row in rows:
        key = (row["name"], row["age"], row["city"])
        if key not in seen:
            seen.add(key)
            result.append(row)
    return result
