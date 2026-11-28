# Manual test cases (Member 8)

Run the program and fill the Result column (Pass / Fail) after every integration round.

| # | Case | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 1 | First run without students.json | Program starts with an empty list | | |
| 2 | Add a student with valid data | "Student added successfully." and data saved | | |
| 3 | Add a duplicate ID | Rejected with an error message | | |
| 4 | Add an ID that contains letters | Rejected, asks again | | |
| 5 | Add age = abc, then age = 5 | Rejected, asks again | | |
| 6 | Add contact = 123 | Rejected, asks again | | |
| 7 | Search by an existing ID | Student is shown | | |
| 8 | Search by a missing ID | "Student not found." | | |
| 9 | Search by part of a name (upper/lower case) | Student is shown | | |
| 10 | Update the name | Name changes and stays after restart | | |
| 11 | Update level = 9 | Rejected, asks again | | |
| 12 | Update a missing ID | "Student not found." | | |
| 13 | Delete and answer n | "Deletion cancelled." and student stays | | |
| 14 | Delete and answer y | Student is deleted | | |
| 15 | Display all with an empty list | "No students found." | | |
| 16 | Invalid menu choice (9 or a letter) | Error message, back to menu | | |
| 17 | Exit with 0 | Data saved and program closes | | |
| 18 | Close and reopen the program | Data is still there | | |
| 19 | Damaged students.json | Warning, backup copy, program starts empty | | |
