"""main.py - Student Information Management System (entry point).

Run with:  python main.py

Only this file calls save_data(), and only after an operation succeeded.
"""

from storage import load_data, save_data
from add_student import add_student
from search_student import search_menu
from update_student import update_student
from delete_student import delete_student
from display_students import display_all


def show_menu():
    """Print the main menu."""
    print()
    print("===== Student Information Management System =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All")
    print("0. Exit")


def main():
    """Load the data, run the menu loop, and save when the user exits."""
    students = load_data()

    try:
        while True:
            show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                if add_student(students):
                    save_data(students)
            elif choice == "2":
                search_menu(students)
            elif choice == "3":
                if update_student(students):
                    save_data(students)
            elif choice == "4":
                if delete_student(students):
                    save_data(students)
            elif choice == "5":
                display_all(students)
            elif choice == "0":
                save_data(students)
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")
    except (KeyboardInterrupt, EOFError):
        # the user pressed Ctrl+C / Ctrl+D: save and leave without an error message
        save_data(students)
        print("\nProgram closed. Data saved.")


if __name__ == "__main__":
    main()
