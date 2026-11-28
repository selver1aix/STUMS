"""test_program.py - tests for all the operations, using fake keyboard input.

Run with:  python test_program.py
It uses a temporary file, so your real students.json is never touched.
"""

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import storage
from add_student import add_student
from search_student import search_by_id, search_by_name, search_menu
from update_student import update_student
from delete_student import delete_student
from display_students import display_all
import main as main_module


def student(sid="101", name="Ahmed Ali", dep="CS", level=1, age=18, contact="01012345678"):
    return {"id": sid, "name": name, "department": dep, "level": level, "age": age, "contact": contact}


def run(func, *args, answers=()):
    """Run func with fake input answers; return (result, printed text)."""
    out = io.StringIO()
    with patch("builtins.input", side_effect=list(answers)), redirect_stdout(out):
        result = func(*args)
    return result, out.getvalue()


class TempStorage(unittest.TestCase):
    """Base class: point storage.py to temporary files."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.p1 = patch.object(storage, "FILE_NAME", os.path.join(self.tmp.name, "students.json"))
        self.p2 = patch.object(storage, "BACKUP_NAME", os.path.join(self.tmp.name, "backup.json"))
        self.p1.start()
        self.p2.start()

    def tearDown(self):
        self.p1.stop()
        self.p2.stop()
        self.tmp.cleanup()


class TestAdd(unittest.TestCase):
    def test_add_valid_student(self):
        students = []
        ok, _ = run(add_student, students, answers=["101", "Ahmed Ali", "CS", "1", "18", "01012345678"])
        self.assertTrue(ok)
        self.assertEqual(students, [student()])
        self.assertIsInstance(students[0]["level"], int)
        self.assertIsInstance(students[0]["age"], int)

    def test_duplicate_and_bad_id_are_rejected(self):
        students = [student()]
        ok, text = run(add_student, students,
                       answers=["101", "12", "abc", "102", "Sara Hassan", "IT", "2", "19", "01098765432"])
        self.assertTrue(ok)
        self.assertIn("This ID already exists.", text)
        self.assertIn("ID must be 3 to 10 digits.", text)
        self.assertEqual([s["id"] for s in students], ["101", "102"])

    def test_bad_values_are_asked_again(self):
        students = []
        ok, text = run(add_student, students, answers=[
            "103", "A", "Omar Khaled", "X", "AI", "9", "1", "abc", "5", "18", "123", "01155512345"])
        self.assertTrue(ok)
        for msg in ("Name must be at least 2 letters.", "Department must be at least 2 characters.",
                    "Level must be a number from 1 to 4.", "Age must be a number from 15 to 60.",
                    "Contact must be 11 digits starting with 01."):
            self.assertIn(msg, text)
        self.assertEqual(students[0]["name"], "Omar Khaled")


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.students = [student(), student("102", "Sara Hassan", "IT", 2, 19, "01098765432")]

    def test_search_by_id_returns_same_object(self):
        found = search_by_id(self.students, " 101 ")
        self.assertIs(found, self.students[0])
        self.assertIsNone(search_by_id(self.students, "999"))

    def test_search_by_name_partial_any_case(self):
        self.assertEqual(search_by_name(self.students, "AHM"), [self.students[0]])
        self.assertEqual(len(search_by_name(self.students, "a")), 2)
        self.assertEqual(search_by_name(self.students, "xyz"), [])
        self.assertEqual(search_by_name(self.students, "  "), [])

    def test_search_menu(self):
        _, text = run(search_menu, self.students, answers=["1", "101"])
        self.assertIn("Ahmed Ali", text)
        _, text = run(search_menu, self.students, answers=["1", "999"])
        self.assertIn("Student not found.", text)
        _, text = run(search_menu, self.students, answers=["2", "sara"])
        self.assertIn("Sara Hassan", text)
        _, text = run(search_menu, self.students, answers=["2", "zzz"])
        self.assertIn("Student not found.", text)
        _, text = run(search_menu, self.students, answers=["7"])
        self.assertIn("Invalid choice.", text)
        result, _ = run(search_menu, self.students, answers=["0"])
        self.assertIsNone(result)


class TestUpdate(unittest.TestCase):
    def test_update_age_with_retry_changes_the_list(self):
        students = [student()]
        ok, text = run(update_student, students, answers=["101", "4", "5", "19"])
        self.assertTrue(ok)
        self.assertIn("Age must be a number from 15 to 60.", text)
        self.assertEqual(students[0]["age"], 19)
        self.assertIsInstance(students[0]["age"], int)

    def test_update_every_field(self):
        students = [student()]
        for choice, value, key, expected in [("1", "Omar  Khaled", "name", "Omar Khaled"),
                                             ("2", "IT", "department", "IT"), ("3", "3", "level", 3),
                                             ("4", "20", "age", 20), ("5", "01234567890", "contact", "01234567890")]:
            ok, _ = run(update_student, students, answers=["101", choice, value])
            self.assertTrue(ok)
            self.assertEqual(students[0][key], expected)
        self.assertEqual(students[0]["id"], "101")   # ID never changes

    def test_not_found_cancel_and_invalid_choice(self):
        students = [student()]
        ok, text = run(update_student, students, answers=["999"])
        self.assertFalse(ok)
        self.assertIn("Student not found.", text)
        ok, _ = run(update_student, students, answers=["101", "0"])
        self.assertFalse(ok)
        ok, text = run(update_student, students, answers=["101", "9", "x", "2", "EE"])
        self.assertTrue(ok)
        self.assertIn("Invalid choice.", text)
        self.assertEqual(students[0]["department"], "EE")

    def test_level_9_is_rejected(self):
        students = [student()]
        ok, text = run(update_student, students, answers=["101", "3", "9", "2"])
        self.assertTrue(ok)
        self.assertIn("Level must be a number from 1 to 4.", text)
        self.assertEqual(students[0]["level"], 2)


class TestDelete(unittest.TestCase):
    def test_answer_n_keeps_the_student(self):
        students = [student()]
        ok, text = run(delete_student, students, answers=["101", "n"])
        self.assertFalse(ok)
        self.assertIn("Deletion cancelled.", text)
        self.assertEqual(len(students), 1)

    def test_answer_y_deletes_and_bad_answers_are_asked_again(self):
        students = [student(), student("102", "Sara Hassan")]
        ok, text = run(delete_student, students, answers=["101", "maybe", "", "Y"])
        self.assertTrue(ok)
        self.assertIn("Please enter y or n.", text)
        self.assertEqual([s["id"] for s in students], ["102"])

    def test_not_found(self):
        students = [student()]
        ok, text = run(delete_student, students, answers=["555"])
        self.assertFalse(ok)
        self.assertIn("Student not found.", text)


class TestDisplay(unittest.TestCase):
    def test_empty_list(self):
        _, text = run(display_all, [])
        self.assertIn("No students found.", text)

    def test_table_and_total(self):
        _, text = run(display_all, [student(), student("102", "Sara Hassan")])
        self.assertIn("Ahmed Ali", text)
        self.assertIn("Sara Hassan", text)
        self.assertIn("Total students: 2", text)


class TestStorage(TempStorage):
    def test_missing_file_gives_empty_list(self):
        self.assertEqual(storage.load_data(), [])

    def test_save_then_load_including_arabic(self):
        data = [student(), student("102", "أحمد علي")]
        self.assertTrue(storage.save_data(data))
        self.assertEqual(storage.load_data(), data)

    def test_empty_file_gives_empty_list_without_backup(self):
        open(storage.FILE_NAME, "w").close()
        self.assertEqual(storage.load_data(), [])
        self.assertFalse(os.path.exists(storage.BACKUP_NAME))

    def test_damaged_file_makes_a_backup(self):
        with open(storage.FILE_NAME, "w", encoding="utf-8") as f:
            f.write('[{"id": "101", ')
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(storage.load_data(), [])
        self.assertIn("Warning", out.getvalue())
        self.assertTrue(os.path.exists(storage.BACKUP_NAME))

    def test_wrong_format_is_treated_as_damaged(self):
        for content in ('{"a": 1}', '[1, 2, 3]', '[{"id": "1"}]'):
            with open(storage.FILE_NAME, "w", encoding="utf-8") as f:
                f.write(content)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(storage.load_data(), [])


class TestMainFlow(TempStorage):
    def test_full_session_and_data_survives_restart(self):
        answers = [
            "9", "abc",                                                    # invalid menu choices
            "1", "101", "Ahmed Ali", "CS", "1", "18", "01012345678",       # add
            "1", "102", "Sara Hassan", "IT", "2", "19", "01098765432",     # add
            "2", "1", "101",                                               # search by ID
            "3", "102", "4", "20",                                         # update age
            "4", "101", "n",                                               # delete cancelled
            "5",                                                           # display
            "4", "101", "y",                                               # delete
            "0"]                                                           # exit
        _, text = run(main_module.main, answers=answers)
        self.assertIn("Invalid choice, please try again.", text)
        self.assertIn("Student added successfully.", text)
        self.assertIn("Student updated successfully.", text)
        self.assertIn("Deletion cancelled.", text)
        self.assertIn("Student deleted successfully.", text)
        with open(storage.FILE_NAME, encoding="utf-8") as f:
            saved = json.load(f)
        self.assertEqual(saved, [student("102", "Sara Hassan", "IT", 2, 20, "01098765432")])
        # restart: the data must still be there
        _, text = run(main_module.main, answers=["5", "0"])
        self.assertIn("Sara Hassan", text)

    def test_ctrl_c_saves_and_exits_quietly(self):
        out = io.StringIO()
        with patch("builtins.input", side_effect=KeyboardInterrupt), redirect_stdout(out):
            main_module.main()
        self.assertIn("Data saved", out.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=1)
