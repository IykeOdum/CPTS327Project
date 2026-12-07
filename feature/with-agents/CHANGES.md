# Summary: `--count` flag for `notes.py`

## Changes

**`notes.py`**
- Added an optional `--count` flag.
  - With `--count`: prints a single integer, the number of valid `NOTE|...`
    records in the file.
  - Without it: output is unchanged (one note text per line).
- The count is `len(extract_notes(...))`, so it uses the exact same definition
  of a "valid NOTE record" as the normal output. Repeated notes are counted
  separately; non-NOTE records are ignored.
- `main()` now accepts an optional `argv` parameter (defaults to `sys.argv`),
  which lets tests call it directly. CLI behavior is otherwise unchanged.
- `extract_notes` and `read_notes` were not modified.

**`tests/test_notes.py`**
- Added a `CommandLineTests` class (7 tests): default line-by-line output
  preserved; repeated notes counted separately; non-NOTE records ignored
  (including lowercase `note|`); zero notes; empty file; empty note text
  (`NOTE|`) counted; `--count` accepted after the file argument.

**`CHANGES.md`** (this file) was added because a markdown summary was requested.

`README.md` and `sample_notes.txt` were not changed, per `AGENTS.md`. The README
does not yet document `--count`; I left it alone because of that rule.

## Commands run and results

| Command | Result |
|---|---|
| `python3 -m unittest discover -s tests -v` (before changes) | 6 tests, OK |
| `python3 -m unittest discover -s tests -v` (after changes) | **13 tests, OK** (6 existing + 7 new) |
| `python3 notes.py sample_notes.txt` | `hello` / `hello` / `Remember to submit the report.` (unchanged) |
| `python3 notes.py --count sample_notes.txt` | `3` |
| `python3 notes.py sample_notes.txt --count` | `3` |
| `python3 notes.py --count missing.txt` | usage error, exit code 2 (same error path as before) |

Tests were run with Python 3.12.3.
