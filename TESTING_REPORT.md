# Unit 3 — Testing and debugging report

## Executed local tests
- Environment: Python 3.13.18, Linux sandbox.
- Command: `python -m unittest discover -s tests -v`.
- Result: **16 tests passed**.
- Actual output: `../reports/test_output.txt`.
- Actual CLI demo stdout: `../reports/console_output.txt`.
- `../screenshots/console_output.png` is a browser screenshot of the captured stdout rendering; it is not a fabricated interactive terminal session.
- Remote GitHub Actions and personal user-acceptance testing have not been performed.

## Dry run and boundary verification
| Case | Input | Expected / verified result |
|---|---|---|
| Known average | Marks 60, 80, 100 | 80.00; grade A |
| Lower/upper mark boundaries | 0 and 100 | Accepted |
| Invalid marks | -1, 101, NaN, infinity, bool | Rejected |
| Grade transition | 39.99 / 40; 89.99 / 90 | F / E; A / A+ |
| Attendance | 8 present / 10 total | 80% |
| No sessions | 0 present / 0 total | Unknown/N/A |
| Impossible attendance | 11 present / 10 total | Rejected |
| Duplicate roll | Same roll with different case | Rejected, original retained |
| Empty collection | Display/report before add | Empty message / count zero |
| Unsupported menu | Nonexistent choice then 0 | Error message then clean exit |
| Save/load integration | Add → Save → restart → update marks/attendance → Save → delete | Snapshot round-trip and lifecycle pass |
| Broken file | Malformed JSON / unsupported schema | Friendly load failure; no overwrite |
| File failure | Simulated permission error during replacement | Existing snapshot retained and temporary removed |
| Spreadsheet export | Name starting = | Formula-like text neutralized with leading apostrophe |

## Logical dry run
For marks 60, 80, 100: start sum=0; add 60 -> 60; add 80 -> 140; add 100 -> 240; count=3; average=240/3=80. Test thresholds descending: average<90, average>=80 -> grade A. Attendance is 8/10*100=80%. State is mutated only after all fields validate.

## Debugging observations
Validation is shared to prevent drift in grade/attendance boundaries. Empty collections are handled before min/max/division. Updates validate temporary copies. Durable saves use same-directory replacement. Analytics tests compare results to a manually computed fixture rather than only checking whether code runs. A nonfatal Seaborn 0.13/Matplotlib 3.11 boxplot deprecation warning can occur; charts still render.

## User testing worksheet
Run the acceptance scenarios yourself in your local environment and record date, tester, observed result, and any issues. Personal user feedback and learning reflections have intentionally not been fabricated.

## Additional executed smoke checks

The actual CLI report-export menu generated 24 student report cards, one class text report, and a long-format subject CSV in an isolated temporary directory. Representative class/student reports are included in `reports/`.
