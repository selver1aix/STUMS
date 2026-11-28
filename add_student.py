"""add_student.py - add a new student."""

from validation import (
    is_valid_id, is_id_unique, is_valid_name, is_valid_department,
    is_valid_level, is_valid_age, is_valid_contact, get_valid_input,
)


def add_student(students):
    """Ask for the student's data, validate it, and append it to the list.

    Returns True if a student was added.
    """
    print("--- Add Student ---")

    # the ID has two different errors, so it gets its own loop
    while True:
        student_id = input("ID: ").strip()
        if not is_valid_id(student_id):
            print("ID must be 3 to 10 digits.")
        elif not is_id_unique(students, student_id):
            print("This ID already exists.")
        else:
            break

    name = get_valid_input("Name: ", is_valid_name, "Name must be at least 2 letters.")
    department = get_valid_input("Department: ", is_valid_department,
                                 "Department must be at least 2 characters.")
    level = get_valid_input("Level (1-4): ", is_valid_level, "Level must be a number from 1 to 4.")
    age = get_valid_input("Age: ", is_valid_age, "Age must be a number from 15 to 60.")
    contact = get_valid_input("Contact (11 digits): ", is_valid_contact,
                              "Contact must be 11 digits starting with 01.")

    student = {
        "id": student_id,
        "name": " ".join(name.split()),   # remove extra spaces between words
        "department": department,
        "level": int(level),              # safe: already validated
        "age": int(age),
        "contact": contact,
    }
    students.append(student)
    print("Student added successfully.")
    return True
