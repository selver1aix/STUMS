# Student Information Management System

CET111 applied project. The program manages student records: add, search, update, delete, display, and save the data in a JSON file.

The project has two parts that follow the same rules:

| Part | Files | How to use it |
|------|-------|---------------|
| Python program (the main project) | `main.py` and the other `.py` files | Run on a computer with Python |
| Web page (demo) | `index.html` | Open it in any browser, or use the GitHub Pages link below |

## Live demo (GitHub Pages)
After you turn on GitHub Pages for this repository, the web page is available at:

    https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/

(Replace the two names with your GitHub user name and the repository name.)

## Run the Python program
GitHub only stores the code and cannot run Python programs, so run it on your computer:

1. Install Python 3.8 or newer from python.org (tick "Add Python to PATH").
2. Download this repository (green Code button, then Download ZIP) and unzip it.
3. Open the folder in VS Code, open `main.py`, and press the Run button. Or open a terminal in the folder and type:

        python main.py

## Features
- Add a student, with validation and a duplicate-ID check
- Search by ID or by name (part of the name, any letter case)
- Update a student's data (the ID cannot be changed)
- Delete a student after confirmation (y/n)
- Display all students in a table
- The data is saved in `students.json` and loaded again when the program starts

## Validation rules
| Field | Rule |
|-------|------|
| id | 3 to 10 digits, not used before |
| name | at least 2 letters, letters and spaces only |
| department | at least 2 characters |
| level | a number from 1 to 4 |
| age | a number from 15 to 60 |
| contact | 11 digits, starts with 01 |

## Flowchart
![Program flowchart](docs/flowchart.png)

## Files
| File | Purpose |
|------|---------|
| `main.py` | Menu loop and integration (the only file that calls `save_data`) |
| `validation.py` | Input validation functions |
| `add_student.py` | Add a student |
| `search_student.py` | Search by ID or name |
| `update_student.py` | Update a student |
| `delete_student.py` | Delete a student with confirmation |
| `display_students.py` | Print one student, a table, or all students |
| `storage.py` | Load and save `students.json` (the only file that touches it) |
| `test_validation.py`, `test_program.py` | Automatic tests |
| `tests/test_cases.md` | Manual test cases |
| `sample_students.json` | Demo data (copy it to `students.json` before the demo) |
| `index.html` | The web page version |

## Data format
Each student is a dictionary, and all students are stored in a list:

    {"id": "101", "name": "Ahmed Ali", "department": "CS", "level": 1, "age": 18, "contact": "01012345678"}

The web page reads and writes the same `students.json` format (use Open file, or Import and Export).

## Run the tests
    python test_validation.py
    python test_program.py

## Team
TODO: write the team members and the part each one is responsible for.
