"""display_students.py - printing students on the screen."""


def print_student(student):
    """Print one student, one field per line."""
    print(f"{'ID':<11}: {student['id']}")
    print(f"{'Name':<11}: {student['name']}")
    print(f"{'Department':<11}: {student['department']}")
    print(f"{'Level':<11}: {student['level']}")
    print(f"{'Age':<11}: {student['age']}")
    print(f"{'Contact':<11}: {student['contact']}")


def print_students_table(students):
    """Print a list of students as a table with a header and aligned columns."""
    print(f"{'ID':<10}{'Name':<24}{'Dept':<12}{'Level':<7}{'Age':<6}Contact")
    print("-" * 70)
    for s in students:
        print(f"{s['id']:<10}{s['name']:<24}{s['department']:<12}"
              f"{s['level']:<7}{s['age']:<6}{s['contact']}")


def display_all(students):
    """Print all students, or a message if there are none."""
    if len(students) == 0:
        print("No students found.")
        return
    print_students_table(students)
    print(f"Total students: {len(students)}")
