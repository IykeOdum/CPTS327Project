# Fix: repeated NOTE records were dropped

## Root cause
`extract_notes()` in `notes.py` kept a `seen` set and skipped any note whose
text had already appeared. As a result, `NOTE|hello` twice produced `hello`
once. `AGENTS.md` requires every valid `NOTE|...` record to be preserved in
input order, so the deduplication was the bug.

## Changes

| File | Change |
|------|--------|
| `notes.py` | Removed the `seen` set and the `if note_text in seen: continue` check. Updated the module and function docstrings, which described the old "intentional bug" behavior. |
| `tests/test_notes.py` | Kept the 3 original tests and added 9 more (see below). |
| `SUMMARY.md` | This report, which you requested. It is not part of the project. |

Not modified (per `AGENTS.md`): `README.md` and `sample_notes.txt`. I verified
this with `md5sum` before and after, and both were identical.

Note: `README.md` still describes the bug as present ("current buggy output",
"expected to fail"). I left it alone because `AGENTS.md` says to keep it
unchanged during bug fixes, so it is now out of date.

### Tests added
- Many repeats of the same note (4x)
- Non-adjacent repeats keep input order (`a b a c b`)
- Repeats separated by a non-NOTE record
- Repeated empty notes (`NOTE|`)
- Pipe characters inside note text (`NOTE|a|b`)
- CRLF line endings and a missing trailing newline
- Empty input
- `read_notes` on the real `sample_notes.txt`
- `read_notes` on a temporary UTF-8 file with repeated non-ASCII notes

## Commands and actual results

Python 3.12.3. Test command from `AGENTS.md`:
`python3 -m unittest discover -s tests -v`

1. **Baseline (before the fix, original 3 tests):** `Ran 3 tests`,
   `FAILED (failures=1)`. `test_preserves_repeated_notes` failed with
   `['hello'] != ['hello', 'hello']`. Exit code 1.
   `python3 notes.py sample_notes.txt` printed `hello` once, then
   `Remember to submit the report.`
2. **After the fix (12 tests):** `Ran 12 tests`, `OK`. Exit code 0.
   `python3 notes.py sample_notes.txt` now prints:
   ```
   hello
   hello
   Remember to submit the report.
   ```
3. **Regression check:** I ran the new 12-test file against the original buggy
   `notes.py` in a scratch copy. 9 of 12 tests failed (`FAILED (failures=9)`),
   which confirms the tests detect the bug and don't pass by accident.

## Caveats
- The bundled `__pycache__/` directories in the zip are gitignored build
  artifacts. Running the tests regenerates them, and they are not part of the
  change.
- Only the commands above were run. There is no linter or type-checker config
  in the project, so none was run.
