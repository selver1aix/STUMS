"""search_student.py - search for students.

search_by_id returns the SAME dictionary that is inside the list (not a copy),
because update_student.py edits it and delete_student.py removes it.
"""

from display_students import print_student, print_students_table


def search_by_id(students, student_id):
    """Return the student dictionary with this id, or None if not found."""
    student_id = student_id.strip()
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def search_by_name(students, name):
    """Return a list of students whose name contains the given text (any letter case)."""
    text = name.strip().lower()
    if text == "":
        return []
    return [s for s in students if text in s["name"].lower()]


def search_menu(students):
    """Show the search menu and print the result."""
    print("--- Search Student ---")
    print("1. Search by ID")
    print("2. Search by name")
    print("0. Back")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        student = search_by_id(students, input("Enter student ID: "))
        if student is None:
            print("Student not found.")
        else:
            print_student(student)
    elif choice == "2":
        results = search_by_name(students, input("Enter student name: "))
        if len(results) == 0:
            print("Student not found.")
        else:
            print_students_table(results)
            print(f"Students found: {len(results)}")
    elif choice == "0":
        return
    else:
        print("Invalid choice.")
