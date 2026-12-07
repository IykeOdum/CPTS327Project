# Change Summary: `--count` flag for `notes.py`

## What changed

### `notes.py`
- Added an optional `--count` flag (`action="store_true"`).
  - With `--count`: prints a single integer, the number of NOTE records.
  - Without it: output is the same line-by-line note text as before.
- The count is `len(extract_notes(...))`, so it uses exactly the same definition
  of a NOTE record as the normal output. Repeated notes are each counted, and
  non-NOTE records are ignored.
- `main()` now accepts an optional `argv` parameter (`main(argv=None)`), so it can
  be tested directly. Command-line behavior is unchanged.

### `tests/test_notes.py`
Added a `MainCliTests` class (8 tests), run through `main()` with captured stdout:
- default output is still line-by-line, and still keeps repeats
- `--count` counts repeated notes separately (3 identical notes -> `3`)
- `--count` ignores non-NOTE records (including a line like `OTHER|NOTE|b`)
- `--count` prints `0` for a file with no notes and for an empty file
- `--count` works before or after the file argument
- `--count` on `sample_notes.txt` prints `3`

### `README.md`
Documented `--count` and updated the test description.

## Test results

Command: `python -m unittest discover -s tests -v` (Python 3.12.3)

- Before changes: 6 tests, all passed.
- After changes: **14 tests, all passed** (6 existing + 8 new).

Manual checks on `sample_notes.txt`:
- `python notes.py sample_notes.txt` -> `hello`, `hello`, `Remember to submit the report.` (unchanged)
- `python notes.py sample_notes.txt --count` -> `3`

## Notes / assumptions
- "Valid NOTE record" is interpreted as the existing rule: a line starting with
  `NOTE|`. An empty note (`NOTE|`) is therefore counted, as it is already printed
  (as a blank line) in normal mode. Tell me if you want stricter validation.
- The code was run on Python 3.12; the project targets 3.10+ and uses nothing newer.
