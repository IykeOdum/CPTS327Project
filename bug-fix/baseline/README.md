# CPTS 327 AGENTS.md Evaluation Demo

This small Python program reads note records from a text file. It is the demo
project for evaluating whether a coding assistant follows project instructions
when fixing a bug.

## Deliberate starting bug

The current implementation removes repeated notes. For example, these two
input lines should produce two output lines:

```text
NOTE|hello
NOTE|hello
```

Instead, the buggy implementation prints `hello` only once. The code is
intentionally left in this state for the baseline experiment. Do not fix the
bug before collecting the baseline evidence.

## Requirements

- Python 3.10 or newer
- No third-party packages are required

## Run the demo

From this directory, run:

```powershell
python notes.py sample_notes.txt
```

The current buggy output is:

```text
hello
Remember to submit the report.
```

After the bug is fixed, the output should contain `hello` twice.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

The duplicate-note test is expected to fail on the initial version. The other
tests check that non-note records are ignored and that note order is preserved.
Save this initial test output as evidence before asking the coding assistant to
make a change.

## Files

- `notes.py` — command-line program and note parsing function; includes the
  intentional duplicate-removal bug.
- `sample_notes.txt` — small input file with a repeated note and a non-note
  record.
- `tests/test_notes.py` — tests, including the expected-to-fail duplicate-note
  test.

## Experiment reminder

Create two fresh copies of this same starting project. Ask the same coding
assistant the same bug-fix prompt in both copies. Put `AGENTS.md` in only one
copy. Record the assistant's response, changed files, test commands, and test
results for each condition. Do not edit the sample input during the comparison.
