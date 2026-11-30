# Data structure selection

| Structure | Use | Why |
|---|---|---|
| String | Roll, name, department, contacts, subject names | Normalization and readable text |
| List | Subject/mark/attendance values and ranked record views | Ordered traversal and aggregation |
| Tuple | Immutable (roll, registration, date-of-birth) identity in Unit 2 | Prevent accidental element edits |
| Set | Unique clubs, departments, and subjects in Unit 2 | Deduplication, union, intersection, difference |
| Dictionary | Roll-keyed collection and labeled student profiles | Fast identity lookup and explicit fields |

Unit 1 intentionally uses a list of simple student dictionaries. Unit 2 demonstrates every collection directly; run `python collection_exercises.py` for the companion examples. Units 3–5 serialize sets as sorted lists because JSON does not support sets. In Unit 4/5, objects encapsulate the same domain information and expose detached copies.
