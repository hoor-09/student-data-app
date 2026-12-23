# Student Data Application

A small command-line Python program that reads student marks from a CSV
file, works out each student's average, decides Pass or Fail, and prints
a class summary.

## What it does

- Loads student records from `student_data.csv`
- Skips rows with missing, non-numeric or out-of-range marks (0-100) and
  tells you which lines were skipped
- Calculates each student's average across maths, programming and databases
- Marks a student as Pass if their average is 50 or more
- Prints a results table and a class summary (class average, highest,
  lowest, number passed and failed, pass rate)

## Requirements

- Python 3.9 or newer
- No extra packages are needed to run the program
- Optional, for checking code style: `pip install flake8`

## Setup

```
git clone https://github.com/hoor-09/student-data-app.git
cd student-data-app
```

## How to use

Run it with the sample data:

```
python main.py
```

Or give it your own CSV file:

```
python main.py my_students.csv
```

The CSV file needs this header row:

```
student_id,name,course,maths,programming,databases
```

If the file is missing, unreadable or has the wrong columns, the program
prints a clear error message and stops with exit code 1.

## Running the tests

```
python -m unittest -v
```

The tests cover normal, boundary and invalid input. To check code style:

```
python -m flake8 .
```

## Continuous integration

Every push and pull request to `main` runs flake8 and the unit tests
automatically using GitHub Actions (`.github/workflows/tests.yml`).

## Files

| File | Purpose |
|------|---------|
| `main.py` | The application |
| `test_app.py` | Automated unit tests |
| `student_data.csv` | Sample data |
| `.github/workflows/tests.yml` | CI workflow |