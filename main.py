"""Student Data Application: load student records from a CSV file, calculate each
student's average mark, decide Pass/Fail, and print a class summary."""
import csv
import sys

DATA_FILE = "student_data.csv"
SUBJECTS = ["maths", "programming", "databases"]
PASS_MARK = 50   # a student passes if the average mark is at least this value


def load_students(path):
    """Read the CSV file. Return (students, skipped_lines).

    A row is skipped if a mark is missing, not a number, or outside 0-100,
    so one bad record cannot crash the program.
    """
    students, skipped = [], []
    try:
        with open(path, newline="", encoding="utf-8") as file:
            for line_number, row in enumerate(csv.DictReader(file), start=2):
                try:
                    marks = {subject: float(row[subject]) for subject in SUBJECTS}
                    if any(mark < 0 or mark > 100 for mark in marks.values()):
                        raise ValueError("mark outside 0-100")
                except (ValueError, TypeError, KeyError):
                    skipped.append(line_number)
                    continue
                students.append({"id": row["student_id"], "name": row["name"],
                                 "course": row["course"], **marks})
    except FileNotFoundError:
        print(f"Error: the file '{path}' was not found.")
        sys.exit(1)
    return students, skipped


def calculate_average(student):
    """Return the average of a student's subject marks."""
    return sum(student[subject] for subject in SUBJECTS) / len(SUBJECTS)


def determine_result(average, pass_mark=PASS_MARK):
    """Return 'Pass' if the average reaches the pass mark, otherwise 'Fail'."""
    return "Pass" if average >= pass_mark else "Fail"


def add_results(students):
    """Add 'average' and 'result' to every student record."""
    for s in students:
        s["average"] = calculate_average(s)
        s["result"] = determine_result(s["average"])
    return students


def build_summary(students):
    """Return summary statistics for the whole class."""
    total = len(students)
    passed = sum(1 for s in students if s["result"] == "Pass")
    return {
        "total": total,
        "class_average": sum(s["average"] for s in students) / total,
        "highest": max(students, key=lambda s: s["average"]),
        "lowest": min(students, key=lambda s: s["average"]),
        "passed": passed,
        "failed": total - passed,
        "pass_rate": passed / total * 100,
    }


def display_students(students):
    """Print the student records, with average and result, as a table."""
    print(f"{'ID':<6}{'Name':<16}{'Course':<22}{'Maths':>6}{'Prog':>6}{'DB':>6}{'Avg':>8}  Result")
    print("-" * 78)
    for s in students:
        print(f"{s['id']:<6}{s['name']:<16}{s['course']:<22}"
              f"{s['maths']:>6.0f}{s['programming']:>6.0f}{s['databases']:>6.0f}"
              f"{s['average']:>8.1f}  {s['result']}")


def display_summary(summary):
    """Print the class summary."""
    print("\n===== CLASS SUMMARY =====")
    print(f"Total students : {summary['total']}")
    print(f"Class average  : {summary['class_average']:.1f}")
    print(f"Highest average: {summary['highest']['name']} ({summary['highest']['average']:.1f})")
    print(f"Lowest average : {summary['lowest']['name']} ({summary['lowest']['average']:.1f})")
    print(f"Passed         : {summary['passed']}")
    print(f"Failed         : {summary['failed']}")
    print(f"Pass rate      : {summary['pass_rate']:.1f}%")


def main():
    students, skipped = load_students(DATA_FILE)
    print(f"Loaded {len(students)} students.")
    if skipped:
        print(f"Warning: skipped invalid rows at line(s): {', '.join(map(str, skipped))}")
    print()
    add_results(students)
    display_students(students)
    display_summary(build_summary(students))


if __name__ == "__main__":
    main()