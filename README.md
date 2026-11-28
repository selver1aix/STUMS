# Student Information Management System

CET111 applied project - a command-line Python program that manages student records.

## Run
    python main.py

Python 3.8 or newer. No extra libraries are needed.

## Features
- Add a student (with validation and duplicate-ID check)
- Search by ID or by name (part of the name, any letter case)
- Update a student's data (the ID cannot be changed)
- Delete a student after confirmation (y/n)
- Display all students in a table
- Data is saved in students.json and loaded again when the program starts

## Validation rules
| Field | Rule |
|-------|------|
| id | 3 to 10 digits, not used before |
| name | at least 2 letters, letters and spaces only |
| department | at least 2 characters |
| level | a number from 1 to 4 |
| age | a number from 15 to 60 |
| contact | 11 digits, starts with 01 |

## Files
| File | Purpose |
|------|---------|
| main.py | Menu loop and integration (the only file that calls save_data) |
| validation.py | Input validation functions |
| add_student.py | Add a student |
| search_student.py | Search by ID or name |
| update_student.py | Update a student |
| delete_student.py | Delete a student with confirmation |
| display_students.py | Print one student, a table, or all students |
| storage.py | Load and save students.json (the only file that touches it) |
| test_validation.py | Automatic tests for validation.py |
| test_program.py | Automatic tests for all operations, using fake keyboard input |
| tests/test_cases.md | Manual test cases table |
| sample_students.json | Demo data (copy it to students.json before the demo) |

## Data format
Each student is a dictionary, and all students are stored in a list:

    {"id": "101", "name": "Ahmed Ali", "department": "CS", "level": 1, "age": 18, "contact": "01012345678"}

## Run the tests
    python test_validation.py
    python test_program.py

## Team
TODO: write the team members and the part each one is responsible for.
