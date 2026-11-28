"""test_validation.py - automatic tests for validation.py.

Run with:  python test_validation.py
"""

from validation import (
    is_valid_id, is_id_unique, is_valid_name, is_valid_department,
    is_valid_level, is_valid_age, is_valid_contact,
)

# ID: 3 to 10 digits
assert is_valid_id("101") is True
assert is_valid_id("1234567890") is True      # 10 digits (upper edge)
assert is_valid_id("12345678901") is False    # 11 digits
assert is_valid_id("12") is False
assert is_valid_id("abc") is False
assert is_valid_id("12a") is False
assert is_valid_id("") is False
assert is_valid_id("   ") is False
assert is_valid_id(" 101 ") is True           # spaces around are ignored

# unique ID
sample = [{"id": "101"}, {"id": "102"}]
assert is_id_unique(sample, "103") is True
assert is_id_unique(sample, "101") is False
assert is_id_unique([], "101") is True

# name
assert is_valid_name("Ahmed Ali") is True
assert is_valid_name("Al") is True
assert is_valid_name("A") is False
assert is_valid_name("Ahmed123") is False
assert is_valid_name("   ") is False
assert is_valid_name("") is False
assert is_valid_name("أحمد علي") is True      # Arabic names work too

# department
assert is_valid_department("CS") is True
assert is_valid_department("C") is False
assert is_valid_department("") is False
assert is_valid_department("  ") is False

# level
for ok in ("1", "2", "3", "4", " 3 "):
    assert is_valid_level(ok) is True
for bad in ("0", "5", "9", "x", "", "1.5", "-1"):
    assert is_valid_level(bad) is False

# age
for ok in ("15", "18", "60"):
    assert is_valid_age(ok) is True
for bad in ("14", "61", "5", "abc", "", "-20", "18.5"):
    assert is_valid_age(bad) is False

# contact
assert is_valid_contact("01012345678") is True
assert is_valid_contact("123") is False
assert is_valid_contact("02012345678") is False
assert is_valid_contact("0101234567") is False      # 10 digits
assert is_valid_contact("010123456789") is False    # 12 digits
assert is_valid_contact("0101234567a") is False
assert is_valid_contact("") is False

# digits that are not 0-9 (Arabic-Indic, superscript) must be rejected and must NOT crash
for weird in ("١٢٣", "²", "①"):
    assert is_valid_id(weird) is False
    assert is_valid_age(weird) is False
    assert is_valid_level(weird) is False

# None or numbers must not crash
assert is_valid_age(None) is False
assert is_valid_age(18) is True

print("All tests passed.")
