"""Unit tests for the Student Data Application.

Run them with:  python3 -m unittest -v
"""
import contextlib
import io
import os
import tempfile
import unittest

import main

HEADER = "student_id,name,course,maths,programming,databases\n"


class FileTestCase(unittest.TestCase):
    """Base class with a helper that writes a temporary CSV file."""

    def make_file(self, content):
        """Write content to a temporary file and return its path."""
        with tempfile.NamedTemporaryFile(
                "w", suffix=".csv", delete=False, encoding="utf-8") as tmp:
            tmp.write(content)
        self.addCleanup(os.remove, tmp.name)
        return tmp.name

    def run_main(self, path):
        """Run main.main(path). Return (exit_code, printed_text)."""
        with contextlib.redirect_stdout(io.StringIO()) as output:
            code = main.main(path)
        return code, output.getvalue()


class TestNormalCases(FileTestCase):
    """Typical, valid input."""

    def test_average_of_three_marks(self):
        student = {"maths": 60, "programming": 70, "databases": 80}
        self.assertEqual(main.calculate_average(student), 70)

    def test_valid_file_loads_every_student(self):
        path = self.make_file(HEADER + "S1,Ann,CS,70,80,90\n"
                              "S2,Ben,CS,50,60,70\n")
        students, skipped = main.load_students(path)
        self.assertEqual(len(students), 2)
        self.assertEqual(skipped, [])

    def test_summary_figures(self):
        students = [
            {"name": "A", "maths": 90, "programming": 90, "databases": 90},
            {"name": "B", "maths": 30, "programming": 30, "databases": 30},
        ]
        summary = main.build_summary(main.add_results(students))
        self.assertEqual(summary["total"], 2)
        self.assertEqual(summary["passed"], 1)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["pass_rate"], 50)
        self.assertEqual(summary["class_average"], 60)
        self.assertEqual(summary["highest"]["name"], "A")

    def test_main_prints_table_and_summary(self):
        path = self.make_file(HEADER + "S1,Ann,CS,70,80,90\n")
        code, text = self.run_main(path)
        self.assertEqual(code, 0)
        self.assertIn("Ann", text)
        self.assertIn("CLASS SUMMARY", text)


class TestBoundaryCases(FileTestCase):
    """Values on or just beyond the edge of what is allowed."""

    def test_pass_mark_boundary(self):
        self.assertEqual(main.determine_result(50), "Pass")    # on the mark
        self.assertEqual(main.determine_result(49.9), "Fail")   # just below

    def test_lowest_and_highest_marks_are_accepted(self):
        self.assertEqual(main.parse_mark("0"), 0)
        self.assertEqual(main.parse_mark("100"), 100)

    def test_marks_just_outside_the_range_are_rejected(self):
        for text in ("-0.1", "100.1"):
            with self.assertRaises(ValueError):
                main.parse_mark(text)

    def test_class_of_one_student(self):
        students = [{"name": "Solo", "maths": 50, "programming": 50,
                     "databases": 50}]
        summary = main.build_summary(main.add_results(students))
        self.assertEqual(summary["highest"]["name"], "Solo")
        self.assertEqual(summary["lowest"]["name"], "Solo")
        self.assertEqual(summary["pass_rate"], 100)


class TestInvalidInput(FileTestCase):
    """Bad data and bad files must be handled without crashing."""

    def test_bad_rows_are_skipped(self):
        path = self.make_file(HEADER + "S1,Good,CS,70,70,70\n"
                              "S2,Missing,CS,,70,70\n"
                              "S3,Text,CS,abc,70,70\n"
                              "S4,TooHigh,CS,150,70,70\n")
        students, skipped = main.load_students(path)
        self.assertEqual(len(students), 1)
        self.assertEqual(skipped, [3, 4, 5])

    def test_nan_mark_is_rejected(self):
        path = self.make_file(HEADER + "S1,Good,CS,70,70,70\n"
                              "S2,NotANumber,CS,nan,70,70\n")
        students, skipped = main.load_students(path)
        self.assertEqual([s["name"] for s in students], ["Good"])
        self.assertEqual(skipped, [3])

    def test_infinite_mark_is_rejected(self):
        with self.assertRaises(ValueError):
            main.parse_mark("inf")

    def test_missing_column_is_reported(self):
        path = self.make_file("student_id,name,course,maths,programming\n"
                              "S1,Ann,CS,70,80\n")
        with self.assertRaises(ValueError) as context:
            main.load_students(path)
        self.assertIn("databases", str(context.exception))

    def test_missing_file_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            main.load_students("this_file_does_not_exist.csv")

    def test_empty_class_cannot_be_summarised(self):
        with self.assertRaises(ValueError):
            main.build_summary([])

    def test_main_reports_a_missing_file(self):
        code, text = self.run_main("this_file_does_not_exist.csv")
        self.assertEqual(code, 1)
        self.assertIn("not found", text)

    def test_main_reports_when_no_row_is_valid(self):
        path = self.make_file(HEADER + "S1,Bad,CS,abc,70,70\n")
        code, text = self.run_main(path)
        self.assertEqual(code, 1)
        self.assertIn("nothing to report", text)


if __name__ == "__main__":
    unittest.main()
    