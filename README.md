# Student Record and Academic Management System — Unit 3

**Reusable functions, durable files, exceptions, and reports.** An independent, runnable project based on the attached student implementation brief (not the trainer's library-management examples).

## Setup
Python **3.10+**. No third-party runtime dependencies for Units 1–4. Unit 5 uses NumPy, Pandas, Matplotlib, Seaborn, Jupyter execution libraries, and python-pptx.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell instead:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```
Open this folder in VS Code/PyCharm and select `.venv` as your Python interpreter. If your system uses `python3` or `py`, substitute it consistently. Commands assume the project root is the current directory.

```bash
python main.py --demo
```
The synthetic sample is in `data/sample_students.json`. Use explicit save/load for real persistence; see the user manual.

## Tests
```bash
python -m unittest discover -s tests -v
```
See `docs/TESTING_REPORT.md` for actual local results and dry-run/boundary cases. GitHub Actions configuration is included but no remote run or upload has occurred.

## Documentation
- `docs/REQUIREMENTS.md` — problem statement, functional and non-functional requirements.
- `docs/DESIGN.md` and `docs/flowcharts/` — algorithms, SVG flowcharts, and pseudocode.
- `docs/DATA_STRUCTURES.md` — collection design.
- `docs/USER_MANUAL.md` — usage, paths, save/load, and troubleshooting.
- `docs/EXCEPTIONS.md` — runtime and storage safeguards.
- `docs/TECHNICAL.md` — source architecture and API reference.
- `docs/TESTING_REPORT.md` and `screenshots/` — verified test/output evidence.
- `docs/REFLECTION_TEMPLATE.md` — personal reflection worksheet to complete yourself.

## Important limits
Educational, local, single-user software. No authentication or encrypted storage. All supplied student identities and academic records are synthetic. Grades and support thresholds are documented assumptions, not official institutional rules. Read the code and course AI-assistance policy before submission. Reflection and personal user acceptance testing must be completed by you; they are not invented in this package.

## GitHub
This ZIP contains repository-ready source and documentation, including `.github/workflows/tests.yml`. No Git repository, remote branch, commit, or pull request was created. To upload, create your own repository and upload the extracted contents (including hidden files) or initialize Git locally and push after reviewing the files. Never publish real student information or share account tokens in chat.
