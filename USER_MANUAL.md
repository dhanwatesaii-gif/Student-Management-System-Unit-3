# User manual — Unit 3

1. Run `python main.py` from the project root after following the README setup steps.
2. Choose a numbered operation. Roll lookup ignores surrounding spaces and letter case.
3. Use numeric marks in 0–100 and cumulative whole-number attendance counts.
4. Unsupported menu choices and invalid values show a message and return to the menu.
5. Select 0 to exit. Units 1/2 discard in-memory records; Units 3–5 prompt to save dirty data.
6. Ctrl+C or end-of-input exits without automatically saving partial work. Use explicit Save regularly.

## Version-specific inputs
Unit 1 accepts comma-separated marks. Unit 2 accepts separate comma-separated subject and mark lists plus profile/contact information. Unit 3 accepts `Subject=mark` pairs when adding and a JSON object when updating. Units 4/5 accept a student JSON object for Add and an update JSON object for Update; `data/sample_students.json` contains complete examples.

Minimal JSON record for Units 4/5:
```json
{"roll":"S900","name":"Demo Learner","department":"CS","semester":1,"marks":{"Python":80,"Mathematics":90},"attendance":{"present":18,"total":20}}
```
Update example: `{"name":"Updated Demo Learner"}`. Replace the entire marks mapping when editing subject marks, e.g. `{"marks":{"Python":85,"Mathematics":92}}`. Attendance menu option 9 updates cumulative counts. Existing roll/academic level cannot be changed on an OOP object: delete/re-add deliberately if correcting identity/level.

## Persistent storage (Units 3–5)
- `python main.py --demo` prints reports from the synthetic sample without saving.
- `python main.py --data data/sample_students.json` loads the supplied sample. Saving this session intentionally replaces that selected file; copy it first to keep an untouched fixture.
- Normal `python main.py` starts empty or loads `data/students.json` if it exists.
- Save is explicit. Load asks before discarding unsaved changes. Invalid loads do not replace current memory. Invalid startup snapshots cause an error and exit without rewriting the file.
- Report export writes `reports/generated/class_report.txt` and `academic_records.csv`, plus one numbered `report_card_NNN.txt` per student. Each report includes its roll number; filenames do not use unsanitized student input.

## Dashboard (Unit 5 only)
Open the included `reports/dashboard/dashboard.html` directly in a browser. It works offline with all images embedded. Search filters only the student table; headline cards and charts remain full-dataset summaries, as labeled on the page.

To analyze another compatible CSV, run `python dashboard.py --input path/to/academic.csv --output reports/my_dashboard`. Required columns and cleaning policies are in `DATASET_AND_ANALYTICS.md`. Outputs with the same names are replaced in the chosen directory.

## Troubleshooting
Use Python 3.10 or newer. For permissions errors choose a writable local directory. Restore a corrupt JSON file from a known-good backup rather than overwriting it. No application can recover data that was never saved. Notebooks require a local `python3` Jupyter kernel; run `python -m ipykernel install --user --name python3` if needed.
