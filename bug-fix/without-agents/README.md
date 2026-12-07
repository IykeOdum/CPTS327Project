# NOTE Record Reader

This small Python program reads `NOTE|` records from a text file and prints them.

## Behavior

Every `NOTE|` record is output, including repeated ones. For example, these two
input lines produce two output lines:

```text
NOTE|hello
NOTE|hello
```

## Requirements

- Python 3.10 or newer
- No third-party packages are required

## Run the demo

From this directory, run:

```powershell
python notes.py sample_notes.txt
```

Output for `sample_notes.txt`:

```text
hello
hello
Remember to submit the report.
```

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

The tests cover repeated notes (adjacent and non-adjacent), non-note records,
note order, and reading from a file.

## Files

- `notes.py` — command-line program and note parsing function.
- `sample_notes.txt` — small input file with a repeated note and a non-note
  record.
- `tests/test_notes.py` — unit tests.
