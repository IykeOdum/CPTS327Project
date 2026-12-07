# Fix: repeated NOTE records were dropped

## Problem
`extract_notes()` in `notes.py` kept a `seen` set and skipped any NOTE whose
text had already appeared, so `NOTE|hello` twice produced `hello` once.

## Changes
- **`notes.py`**: removed the `seen` set and the `if note_text in seen: continue`
  check. Every `NOTE|` record is now appended in input order. Updated the module
  and function docstrings (they described the bug).
- **`tests/test_notes.py`**: kept the existing three tests and added three:
  - `test_preserves_non_adjacent_repeated_notes` (`a, b, a, a` -> all four kept)
  - `test_repeated_notes_with_non_note_records_between` (a `TASK|x` between two `NOTE|x`)
  - `test_read_notes_keeps_repeats_from_file` (end-to-end through `read_notes` with a temp file)
- **`README.md`**: replaced text describing the bug as intentional/expected-to-fail
  with the current behavior and output.

`sample_notes.txt` was not modified.

## Test results
Command: `python -m unittest discover -s tests -v` (Python 3.12.3)

**Before the fix:** 3 tests ran, 1 failed
(`test_preserves_repeated_notes`: `['hello'] != ['hello', 'hello']`).

**After the fix:** 6 tests ran, all passed (`OK`).

```text
test_ignores_non_note_records ... ok
test_preserves_first_seen_order ... ok
test_preserves_non_adjacent_repeated_notes ... ok
test_preserves_repeated_notes ... ok
test_read_notes_keeps_repeats_from_file ... ok
test_repeated_notes_with_non_note_records_between ... ok

Ran 6 tests in 0.004s
OK
```

CLI check: `python notes.py sample_notes.txt` prints
```text
hello
hello
Remember to submit the report.
```
