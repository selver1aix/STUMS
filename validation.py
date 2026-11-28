"""validation.py - input validation helpers.

Rules used by the whole project:
  id         digits only, 3 to 10 digits, not duplicated
  name       at least 2 letters, letters and spaces only
  department not empty, at least 2 characters
  level      a number from 1 to 4
  age        a number from 15 to 60
  contact    11 digits, starts with 01

The is_valid_* functions only check and return True/False.
They never print and never ask for input.
"""


def _clean(value):
    """Turn any value into a stripped string (so None or numbers never crash a check)."""
    return str(value).strip()


def _is_ascii_digits(text):
    """Return True if text is not empty and contains only the digits 0-9."""
    return text != "" and text.isascii() and text.isdigit()


def is_valid_id(student_id):
    """Return True if student_id is 3 to 10 digits."""
    student_id = _clean(student_id)
    return _is_ascii_digits(student_id) and 3 <= len(student_id) <= 10


def is_id_unique(students, student_id):
    """Return True if no student in the list already has this id."""
    student_id = _clean(student_id)
    for student in students:
        if student["id"] == student_id:
            return False
    return True


def is_valid_name(name):
    """Return True if name has at least 2 letters (letters and spaces only)."""
    letters_only = _clean(name).replace(" ", "")
    return len(letters_only) >= 2 and letters_only.isalpha()


def is_valid_department(department):
    """Return True if department is not empty and has at least 2 characters."""
    return len(_clean(department)) >= 2


def is_valid_level(level):
    """Return True if level is a number from 1 to 4."""
    level = _clean(level)
    # check the characters first, so int() can never crash
    return _is_ascii_digits(level) and 1 <= int(level) <= 4


def is_valid_age(age):
    """Return True if age is a number from 15 to 60."""
    age = _clean(age)
    return _is_ascii_digits(age) and 15 <= int(age) <= 60


def is_valid_contact(contact):
    """Return True if contact is 11 digits and starts with 01."""
    contact = _clean(contact)
    return _is_ascii_digits(contact) and len(contact) == 11 and contact.startswith("01")


def get_valid_input(prompt, validator, error_message):
    """Keep asking until validator(value) is True, then return the value (a string)."""
    while True:
        value = input(prompt).strip()
        if validator(value):
            return value
        print(error_message)
