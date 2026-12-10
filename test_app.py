"""Unit tests for the Student Data Application. Run with: python3 -m unittest -v"""
import os
import tempfile
import unittest

import main


class TestStudentApp(unittest.TestCase):
    def test_calculate_average(self):
        student = {"maths": 60, "programming": 70, "databases": 80}
        self.assertEqual(main.calculate_average(student), 70)

    def test_pass_mark_boundary(self):
        self.assertEqual(main.determine_result(50), "Pass")     # exactly the pass mark
        self.assertEqual(main.determine_result(49.9), "Fail")   # just below it

    def test_summary_counts(self):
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

    def test_invalid_rows_are_skipped(self):
        content = ("student_id,name,course,maths,programming,databases\n"
                   "S1,Good,CS,70,70,70\n"
                   "S2,Missing,CS,,70,70\n"
                   "S3,Text,CS,abc,70,70\n"
                   "S4,TooHigh,CS,150,70,70\n")
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as tmp:
            tmp.write(content)
        try:
            students, skipped = main.load_students(tmp.name)
        finally:
            os.remove(tmp.name)
        self.assertEqual(len(students), 1)
        self.assertEqual(skipped, [3, 4, 5])


if __name__ == "__main__":
    unittest.main()