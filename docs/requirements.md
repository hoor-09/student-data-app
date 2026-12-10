# Requirements and SDLC Choice

## Functional requirements (what the system must do)

| ID | Requirement | Priority |
|---|---|---|
| FR1 | The system shall load student records (ID, name, course and marks in three subjects) from a CSV file | High |
| FR2 | The system shall display the student information in a readable table | High |
| FR3 | The system shall calculate each student's average mark | High |
| FR4 | The system shall decide whether each student passes or fails (average of at least 50) | High |
| FR5 | The system shall display a class summary: total students, class average, highest and lowest average, number passed and failed, and pass rate | Medium |

## Non-functional requirements (how well it must work)

| ID | Requirement | Category |
|---|---|---|
| NFR1 | If the file is missing, the program shall show a clear error message. Rows with missing or invalid marks shall be skipped with a warning instead of crashing the program | Reliability |
| NFR2 | The output shall be an aligned, easy-to-read table, and the program shall run with a single command | Usability |
| NFR3 | The code shall be split into small commented functions, with the pass mark stored in one constant, so it is easy to change | Maintainability |
| NFR4 | The program shall run on standard Python 3 with no extra libraries | Portability |

## SDLC model: Waterfall

**Choice:** Waterfall.

**Justification**
- **Fixed, small requirements:** the college has listed exactly five things the application must do, and nothing suggests they will change. Waterfall works best when requirements are stable and known in advance.
- **No need for continuous feedback:** there is one developer and one clear brief, so Agile sprints, reviews and a product backlog would add overhead without adding value.
- **Clear deliverable at each stage:** each phase produces something concrete that the task asks for (requirements, then flowchart and pseudocode, then code, then tests), which matches Waterfall's sequence.
- **Documentation matters:** the task requires written requirements and design before coding, which Waterfall emphasises.

**Why not Agile:** Agile suits projects whose needs change as users give feedback. If the college later asks for new features (for example grade bands or exported reports), Agile would then be a better fit.

## Waterfall phases applied to this project

| Phase | Output in this project |
|---|---|
| Requirements | This document |
| Design | `docs/design.md` (flowchart and pseudocode) |
| Implementation | `main.py` |
| Testing | `test_app.py` and a manual run of the program |
| Deployment | The merged `main` branch on GitHub |
| Maintenance | Future changes, each made on its own feature branch |