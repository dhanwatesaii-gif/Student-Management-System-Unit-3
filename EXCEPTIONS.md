# Exception handling and reliability report

Validation rejects blank required strings, duplicate identities, empty subjects, nonfinite marks, invalid semesters, malformed dates of birth, and impossible attendance counts before mutations. Menus report validation failures instead of terminating. EOF/Ctrl+C is handled as an interruption without auto-saving.

Units 3–5 catch file errors, malformed JSON, unsupported schema versions, and decoding failures. Loads build a complete temporary collection; an error leaves the original memory intact. Saving validates the collection and writes a temporary same-directory snapshot before `os.replace`, avoiding partial replacements. Permission failure is tested with a mock so the test is reliable even when run as an administrator. There is no multi-process file lock or backup history; concurrent writes are not supported. CSV/text reports are ordinary non-atomic exports.

The Unit 3 audit log appends only timestamp, action code, and roll, never contact/marks details; it records an in-memory action, not a guarantee of a saved snapshot. Audit write failure emits a warning while keeping the validated in-memory change. Units 4/5 focus on domain objects and do not maintain an audit log.

Unexpected programming bugs are not deliberately hidden in a catch-all Exception handler. A local educational application is not a security boundary: Python private-name mangling is encapsulation, not access control. Files are not encrypted. CSV text exports neutralize leading formula-like characters for spreadsheet safety.
