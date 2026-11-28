"""delete_student.py - delete a student after confirmation."""

from search_student import search_by_id
from display_students import print_student


def delete_student(students):
    """Delete a student after the user confirms.

    Returns True if a student was deleted, False otherwise.
    """
    student = search_by_id(students, input("Enter student ID: "))
    if student is None:
        print("Student not found.")
        return False

    print_student(student)

    while True:
        answer = input("Are you sure you want to delete this student? (y/n): ").strip().lower()
        if answer == "y":
            students.remove(student)
            print("Student deleted successfully.")
            return True
        if answer == "n":
            print("Deletion cancelled.")
            return False
        print("Please enter y or n.")
