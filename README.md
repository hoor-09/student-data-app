# Student Data Application

A simple Python application for a college. It loads student information from a CSV file,
calculates each student's average mark, decides whether the student passes or fails,
and prints a class summary.

## Data
`student_data.csv` is a small simulated dataset (16 students, 3 subject marks each).
One row (S012) deliberately has a missing mark to test that the program handles bad data safely.

## Project documents
See the `docs/` folder for the requirements, SDLC choice, flowchart and pseudocode.

## Features
- Loads student records from a CSV file
- Skips rows with missing or invalid marks and reports them
- Calculates each student's average mark
- Decides Pass or Fail (average of at least 50)
- Prints a class summary: total students, class average, highest and lowest average, number passed and failed, and pass rate

## How to run
    python3 main.py

## How to run the tests
    python3 -m unittest -v