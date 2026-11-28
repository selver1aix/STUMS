"""storage.py - save and load the data from students.json.

This is the ONLY file that touches students.json.
The file is kept next to the program files, whatever folder you run Python from.
"""

import json
import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "students.json")
BACKUP_NAME = os.path.join(BASE_DIR, "students_corrupt_backup.json")

REQUIRED_KEYS = ("id", "name", "department", "level", "age", "contact")


def _is_valid_data(data):
    """Return True if data is a list of dictionaries that have all the student fields."""
    if not isinstance(data, list):
        return False
    for item in data:
        if not isinstance(item, dict):
            return False
        for key in REQUIRED_KEYS:
            if key not in item:
                return False
    return True


def load_data():
    """Load the students list. Return [] if the file is missing, empty, or damaged."""
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        return []  # normal on the first run
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
        if _is_valid_data(data):
            return data
        print("Warning: students.json has an unexpected format.")
    except (json.JSONDecodeError, OSError):
        print("Warning: students.json could not be read.")
    # damaged file: keep a copy so nothing is lost, then start with an empty list
    try:
        shutil.copy(FILE_NAME, BACKUP_NAME)
        print("A backup copy was saved as students_corrupt_backup.json. Starting with an empty list.")
    except OSError:
        print("Starting with an empty list.")
    return []


def save_data(students):
    """Write the students list to the file. Return True on success, False on error."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=4, ensure_ascii=False)
        return True
    except OSError:
        print("Error: could not save the data.")
        return False
