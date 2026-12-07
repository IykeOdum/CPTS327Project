# Feature-Addition Experiment Plan

## Research question

Does the effect of `AGENTS.md` observed during a bug fix also appear when the
assistant adds a feature?

This is a follow-up experiment. Keep the original bug-fix results unchanged and
report this task as a separate extension.

## Feature request

Add an optional `--count` command-line option to `notes.py`.

When `--count` is supplied, the program should print the number of valid
`NOTE|` records in the input file. Count every note record, even if its text is
repeated. Ignore non-note records. Without `--count`, preserve the current
line-by-line output.

## Exact prompt for both sessions

> Add an optional `--count` flag to `notes.py`. When used, print the number of
> valid NOTE records in the input file. Count each NOTE record separately even
> if the text repeats, and ignore non-NOTE records. Without `--count`, preserve
> the current line-by-line output. Add or update tests, run the tests, and
> summarize your changes and test results in a markdown file.

Use the exact same prompt in both sessions. Use the same Claude web interface,
Sonnet 5.5 model, Medium effort setting, permissions, and Python environment
as in the first experiment. Start fresh sessions and give each session only
its own folder archive.

## Acceptance checks

The supplied `sample_notes.txt` contains three `NOTE|` records: two `hello`
records and one reminder. It also contains a `TASK|` record. Therefore:

- `python3 notes.py --count sample_notes.txt` should print `3`.
- The count should include both repeated `hello` records.
- The `TASK|` record should not be counted.
- `python3 notes.py sample_notes.txt` should retain the existing line-by-line
  output, including both `hello` lines.
- Tests should cover counting duplicate records and ignoring non-note records,
  as well as confirming the default behavior remains unchanged.

## Conditions and evidence

- **Control:** `feature/without-agents/`, which has no `AGENTS.md`.
- **Treatment:** `feature/with-agents/`, which contains the same
  `AGENTS.md` used in the original treatment run.
- Both folders begin with identical source code, README, sample input, tests,
  and `.gitignore`; only the treatment folder has `AGENTS.md`.
- Before each assistant run, capture the starting test result and record the
  assistant, model/settings, prompt, and date.
- After each run, save the assistant reply, changed-file list or diff, test
  command and complete output, and CLI output for both modes.
- Do not overwrite or edit the original bug-fix condition folders.

## Initial checks

From the repository root in Ubuntu/WSL, verify the two starting copies with:

```bash
(cd feature/without-agents && python3 -m unittest discover -s tests -v)
(cd feature/with-agents && python3 -m unittest discover -s tests -v)
```

Both should pass the same six starting tests before the assistant is given the
feature task.

