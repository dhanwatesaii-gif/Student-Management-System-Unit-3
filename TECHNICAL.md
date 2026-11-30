# Unit 3 — Technical documentation

## Architecture

`records.py` contains procedural CRUD and report aggregation. `storage.py` handles snapshots/audit/CSV. `reports.py` formats text. `main.py` orchestrates user interactions.

## API/source map

Signatures below are extracted from the delivered source. Read the small named functions in the indicated file for the full implementation; source files themselves are included, not pasted as potentially stale copies.

### `main.py`

- `read_record(input_fn)` — See implementation and tests.
- `main(argv=None, input_fn=input, output=print)` — See implementation and tests.

### `records.py`

- `validate_record(record)` — See implementation and tests.
- `add_student(students, record)` — See implementation and tests.
- `search_student(students, roll)` — See implementation and tests.
- `update_student(students, roll, changes)` — See implementation and tests.
- `delete_student(students, roll)` — See implementation and tests.
- `academic_status(record)` — See implementation and tests.
- `generate_report(students, department=None)` — See implementation and tests.

### `reports.py`

- `report_card(student)` — See implementation and tests.
- `class_report(students)` — See implementation and tests.
- `save_report(text, path)` — See implementation and tests.

### `storage.py`

- `load_data(path)` — See implementation and tests.
- `save_data(students, path)` — See implementation and tests.
- `append_audit(path, action, roll)` — See implementation and tests.
- `safe_cell(value)` — See implementation and tests.
- `export_csv(students, path)` — See implementation and tests.

### `validation.py`

- `text(value, label)` — See implementation and tests.
- `number(value, label, lower=0, upper=100)` — See implementation and tests.
- `integer(value, label, lower=0, upper=1000000)` — See implementation and tests.
- `calculate_average(marks)` — See implementation and tests.
- `calculate_grade(average)` — See implementation and tests.
- `attendance_percentage(present, total)` — See implementation and tests.
- `validate_date(value)` — See implementation and tests.

## Storage and data contracts

Units 1/2 keep data only in memory. Units 3–5 use `{"schema_version":1,"students":[...]}` with normalized roll keys reconstructed on load. Marks are a nonempty subject-to-number mapping; attendance is `{present,total}`. Text and CSV reports are exports, not the source of truth. Unit 2 has a distinct educational collection schema and is not automatically migrated into later snapshots.

## Developer workflow

Run tests from the repository root. Add a failing regression test before changing a validation or persistence rule. Avoid real student records in commits. Keep sample fixtures synthetic. The supplied GitHub Actions workflow runs unit tests on Python 3.11; it has not been executed remotely.

## Future enhancements

Institutional subject/credit policies, attendance dates, schema migration, database persistence, authentication/authorization, protected backups, multi-user transactions, import reconciliation, longitudinal analysis, and broader platform CI. No concurrency or production security guarantees are made.
