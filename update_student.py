"""update_student.py - edit a student's data. The ID can NOT be changed."""

from validation import (
    is_valid_name, is_valid_department, is_valid_level, is_valid_age,
    is_valid_contact, get_valid_input,
)
from search_student import search_by_id
from display_students import print_student

# menu number -> (field name, validator, error message)
FIELDS = {
    "1": ("name", is_valid_name, "Name must be at least 2 letters."),
    "2": ("department", is_valid_department, "Department must be at least 2 characters."),
    "3": ("level", is_valid_level, "Level must be a number from 1 to 4."),
    "4": ("age", is_valid_age, "Age must be a number from 15 to 60."),
    "5": ("contact", is_valid_contact, "Contact must be 11 digits starting with 01."),
}


def update_student(students):
    """Update one field of an existing student.

    Returns True if the student was updated, False otherwise.
    """
    student = search_by_id(students, input("Enter student ID: "))
    if student is None:
        print("Student not found.")
        return False

    print_student(student)

    # ask which field to edit until the choice is valid
    while True:
        print("Choose the field to edit:")
        for number in FIELDS:
            print(f"{number}. {FIELDS[number][0].capitalize()}")
        print("0. Cancel")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Update cancelled.")
            return False
        if choice in FIELDS:
            break
        print("Invalid choice.")

    field, validator, message = FIELDS[choice]
    value = get_valid_input("New value: ", validator, message)

    if field in ("level", "age"):
        value = int(value)
    elif field == "name":
        value = " ".join(value.split())

    student[field] = value   # edits the dictionary that is inside the list
    print("Student updated successfully.")
    return True
