# Unit 3 — Problem analysis and requirements

## Problem statement
Manual registers make student searches, marks calculations, and academic reports slow and prone to inconsistent identifiers or arithmetic errors. This system stores student information and computes repeatable academic summaries through a console interface. Unit 3 focuses on: **Reusable functions, durable files, exceptions, and reports**.

## Actors, inputs, and outputs
An authorized local academic clerk enters synthetic/demo student information: roll, name, department, semester, subject marks, and attendance session counts. Units 2–5 add registration number, date of birth, address, email, and clubs. Outputs are formatted records, average marks, grades, and attendance; later units add class reports, persistent files, and analytics.

## Functional requirements
- Add a student with a normalized, unique roll number; validate before changing state.
- Display and search by roll; make empty and not-found outcomes explicit.
- Calculate arithmetic average and documented grade thresholds.
- Count present/total sessions accurately, treating zero total sessions as unknown.
- Units 2–5: update and delete records; maintain subject/contact/profile relationships.
- Units 3–5: save/load validated schema-versioned JSON, export long-format subject CSVs and text reports, and handle file errors.
- Units 4–5: model students, subjects, exams, attendance, and the academic system through objects and interchangeable policies.
- Unit 5: import/clean CSVs, compute numerical and grouped analysis, render eight charts spanning seven chart types, and export a self-contained HTML dashboard and two analysis notebooks.

## Non-functional requirements
Simplicity (numbered console menu), correctness (finite bounded marks and integer counts), reliability (handled errors and transactional validation), maintainability (small functions/modules), portability (Python 3.10+), reproducibility (synthetic fixtures), and privacy (no production personal information in the sample).

## Explicit scope and assumptions
- Local, single-user educational application; no authentication, multi-user locking, encrypted storage, or remote hosting.
- Roll numbers are case-insensitive, nonempty text and unique per snapshot. Identity changes are rejected by update APIs.
- Semesters are integers 1–12. Marks are finite real values in 0–100. At least one subject is required.
- Grade thresholds: A+ >=90, A >=80, B >=70, C >=60, D >=50, E >=40, F <40. No rounded-value promotion.
- Attendance is cumulative session counts, not a date-based attendance ledger. Zero sessions gives N/A.
- Course/subject association is represented by the per-student subject collection; no timetable or separate course catalog is implemented.
- Averages weight subjects equally; class average weights students equally. These rules are assumptions, not an official institutional policy.
- Units 1/2 deliberately discard data at exit; later units have explicit save/load prompts.
- JSON/text/CSV files are plaintext. Use synthetic data for demonstrations and do not upload real student records publicly.

## Acceptance criteria
Valid add/search/report operations succeed; duplicates and out-of-range inputs are rejected without partial mutation; empty input is safe; grade and attendance boundaries agree with the documented manual checks. Persistent versions round-trip the sample, reject malformed snapshots, and retain previous data on a failed load or replacement. Analytics figures, table, and metrics must be generated from the same cleaned data.
