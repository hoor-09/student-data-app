"""Student Data Application (version 1): load student records from a CSV file and display them."""
import csv
import sys

DATA_FILE = "student_data.csv"
SUBJECTS = ["maths", "programming", "databases"]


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


def display_students(students):
    """Print the student records as a table."""
    print(f"{'ID':<6}{'Name':<16}{'Course':<22}{'Maths':>6}{'Prog':>6}{'DB':>6}")
    print("-" * 62)
    for s in students:
        print(f"{s['id']:<6}{s['name']:<16}{s['course']:<22}"
              f"{s['maths']:>6.0f}{s['programming']:>6.0f}{s['databases']:>6.0f}")


def main():
    students, skipped = load_students(DATA_FILE)
    print(f"Loaded {len(students)} students.")
    if skipped:
        print(f"Warning: skipped invalid rows at line(s): {', '.join(map(str, skipped))}")
    print()
    display_students(students)


if __name__ == "__main__":
    main()