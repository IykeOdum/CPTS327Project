# CPTS 327: AGENTS.md Coding Assistant Evaluation

This repository contains a small Python note-reading demo and two comparisons of coding-assistant work with and without project-specific `AGENTS.md` instructions. The project examines both a **bug-fix task** and a **feature-addition task**.

## Project question

Does providing an `AGENTS.md` file affect a coding assistant’s implementation, testing, or adherence to project constraints? The comparisons use the same note-reader project but different tasks:

1. **Bug fix:** preserve repeated `NOTE|` records instead of dropping duplicates.
2. **Feature addition:** add a `--count` option that prints the number of `NOTE|` records while preserving normal output when the option is absent.

Each task has a control copy without `AGENTS.md` and a treatment copy with it. The project report is maintained separately from this repository.

## Repository layout

| Path | Purpose |
|---|---|
| `bug-fix/README.md` | Instructions and results for the original bug-fix comparison. |
| `bug-fix/baseline/` | Original buggy program and its starting tests. |
| `bug-fix/without-agents/` | Bug-fix control result, without `AGENTS.md`. |
| `bug-fix/with-agents/` | Bug-fix treatment result, with `AGENTS.md`. |
| `feature/FEATURE_TASK_PLAN.md` | Feature-task prompt, acceptance criteria, and procedure. |
| `feature/without-agents/` | Feature-addition control result, without `AGENTS.md`. |
| `feature/with-agents/` | Feature-addition treatment result, with `AGENTS.md`. |

Each experiment result folder contains the program, sample input, tests, and a Markdown change summary. The treatment folders also include `AGENTS.md`. The baseline has no assistant changes.

## Requirements

- Python 3.10 or newer
- No third-party Python packages
- Commands below are written for Ubuntu/WSL and run from the repository root

## Run the bug-fix comparison

The baseline is expected to demonstrate the bug: it prints `hello` once even though the sample contains two `NOTE|hello` records, and one of its three tests fails (`test_preserves_repeated_notes`).

```bash
(cd bug-fix/baseline && python3 notes.py sample_notes.txt)
(cd bug-fix/baseline && python3 -m unittest discover -s tests -v)
```

Run the two fixed versions:

```bash
(cd bug-fix/without-agents && python3 notes.py sample_notes.txt)
(cd bug-fix/without-agents && python3 -m unittest discover -s tests -v)

(cd bug-fix/with-agents && python3 notes.py sample_notes.txt)
(cd bug-fix/with-agents && python3 -m unittest discover -s tests -v)
```

Both fixed versions should print `hello` twice and then `Remember to submit the report.` The recorded summaries report 6 passing tests without `AGENTS.md` and 12 with it.

## Run the feature-addition comparison

Run both modes in each condition. In normal mode, the program should print each note on its own line. In count mode, the sample file should produce `3`.

```bash
(cd feature/without-agents && python3 notes.py sample_notes.txt)
(cd feature/without-agents && python3 notes.py --count sample_notes.txt)
(cd feature/without-agents && python3 -m unittest discover -s tests -v)

(cd feature/with-agents && python3 notes.py sample_notes.txt)
(cd feature/with-agents && python3 notes.py --count sample_notes.txt)
(cd feature/with-agents && python3 -m unittest discover -s tests -v)
```

The recorded summaries report 14 passing tests without `AGENTS.md` and 13 with it. They report that `--count` counts duplicate NOTE records, ignores other record types, and works before or after the filename.

## Recorded findings

In both task comparisons, the assistants’ summaries report that the central requested behavior worked and that their post-change tests passed. The number and selection of tests differed between conditions, so totals alone do not establish which test suite was stronger. In the bug-fix comparison, the no-`AGENTS.md` run updated its README, while the treatment README remained unchanged under an explicit bug-fix constraint. In the feature comparison, the no-`AGENTS.md` README documented `--count`; the treatment README did not. The instruction’s README restriction was scoped to bug fixes, so its effect on the feature task is uncertain.

There was one run per condition per task. Treat these results as observations from this project, not as proof that `AGENTS.md` caused every difference or that the pattern generalizes to other assistants or projects. The feature-run details are summarized in the supplied Markdown change summaries; complete captured session metadata and test transcripts are not included here.

## Experiment details

- See [`bug-fix/README.md`](bug-fix/README.md) for the bug-fix prompt, procedure, and result details.
- See [`feature/FEATURE_TASK_PLAN.md`](feature/FEATURE_TASK_PLAN.md) for the feature prompt and acceptance criteria.
- Each condition folder contains its own `CHANGES.md` or `SUMMARY.md` with the assistant-reported changes and test results.
