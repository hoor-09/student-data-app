"""Student Data Application.

Loads student records from a CSV file, calculates each student's average
mark, decides Pass/Fail and prints a class summary.
"""
import csv
import sys

DATA_FILE = "student_data.csv"
REQUIRED_COLUMNS = ["student_id", "name", "course",
                    "maths", "programming", "databases"]
SUBJECTS = ["maths", "programming", "databases"]
PASS_MARK = 50  # a student passes if the average mark is at least this
MIN_MARK = 0
MAX_MARK = 100
TABLE_WIDTH = 78


def parse_mark(text):
    """Convert text to a mark between MIN_MARK and MAX_MARK.

    Raise ValueError if the text is not a number in that range. The text
    'nan' is rejected too, because NaN is never inside a range.
    """
    mark = float(text)  # ValueError for '' or 'abc', TypeError for None
    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError(f"mark {text!r} is outside {MIN_MARK}-{MAX_MARK}")
    return mark


def load_students(path):
    """Read the CSV file and return (students, skipped_lines).

    A row is skipped if a mark is missing, not a number or outside 0-100,
    so one bad record cannot crash the program.

    Raise FileNotFoundError or PermissionError if the file cannot be
    opened, and ValueError if required columns are missing.
    """
    students, skipped = [], []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        missing = [column for column in REQUIRED_COLUMNS
                   if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(
                f"the file is missing column(s): {', '.join(missing)}")
        for line_number, row in enumerate(reader, start=2):
            try:
                marks = {subject: parse_mark(row[subject])
                         for subject in SUBJECTS}
            except (ValueError, TypeError):
                skipped.append(line_number)
                continue
            students.append({"id": row["student_id"], "name": row["name"],
                             "course": row["course"], **marks})
    return students, skipped


def calculate_average(student):
    """Return the average of a student's subject marks."""
    return sum(student[subject] for subject in SUBJECTS) / len(SUBJECTS)


def determine_result(average, pass_mark=PASS_MARK):
    """Return 'Pass' if the average reaches the pass mark, else 'Fail'."""
    return "Pass" if average >= pass_mark else "Fail"


def add_results(students):
    """Add 'average' and 'result' to every student record."""
    for student in students:
        student["average"] = calculate_average(student)
        student["result"] = determine_result(student["average"])
    return students


def build_summary(students):
    """Return summary statistics for the whole class.

    Raise ValueError if there are no students to summarise.
    """
    if not students:
        raise ValueError("there are no students to summarise")
    total = len(students)
    passed = sum(1 for student in students if student["result"] == "Pass")
    return {
        "total": total,
        "class_average": sum(s["average"] for s in students) / total,
        "highest": max(students, key=lambda student: student["average"]),
        "lowest": min(students, key=lambda student: student["average"]),
        "passed": passed,
        "failed": total - passed,
        "pass_rate": passed / total * 100,
    }


def display_students(students):
    """Print the student records, with average and result, as a table."""
    print(f"{'ID':<6}{'Name':<16}{'Course':<22}{'Maths':>6}{'Prog':>6}"
          f"{'DB':>6}{'Avg':>8}  Result")
    print("-" * TABLE_WIDTH)
    for student in students:
        print(f"{student['id']:<6}{student['name']:<16}"
              f"{student['course']:<22}{student['maths']:>6.0f}"
              f"{student['programming']:>6.0f}{student['databases']:>6.0f}"
              f"{student['average']:>8.1f}  {student['result']}")


def display_summary(summary):
    """Print the class summary."""
    highest, lowest = summary["highest"], summary["lowest"]
    print("\n===== CLASS SUMMARY =====")
    print(f"Total students : {summary['total']}")
    print(f"Class average  : {summary['class_average']:.1f}")
    print(f"Highest average: {highest['name']} ({highest['average']:.1f})")
    print(f"Lowest average : {lowest['name']} ({lowest['average']:.1f})")
    print(f"Passed         : {summary['passed']}")
    print(f"Failed         : {summary['failed']}")
    print(f"Pass rate      : {summary['pass_rate']:.1f}%")


def main(path=DATA_FILE):
    """Run the application. Return 0 on success and 1 if it cannot run."""
    try:
        students, skipped = load_students(path)
    except FileNotFoundError:
        print(f"Error: the file '{path}' was not found.")
        return 1
    except PermissionError:
        print(f"Error: no permission to read '{path}'.")
        return 1
    except OSError as error:
        print(f"Error: could not open '{path}': {error.strerror}.")
        return 1
    except (ValueError, csv.Error) as error:
        print(f"Error: could not read '{path}': {error}.")
        return 1

    print(f"Loaded {len(students)} students.")
    if skipped:
        lines = ", ".join(map(str, skipped))
        print(f"Warning: skipped invalid rows at line(s): {lines}")
    if not students:
        print("No valid student records were found, "
              "so there is nothing to report.")
        return 1

    print()
    add_results(students)
    display_students(students)
    display_summary(build_summary(students))
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
