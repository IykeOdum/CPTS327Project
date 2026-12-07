# Bug-Fix Comparison: Repeated NOTE Records

This folder contains the baseline and both outcomes for the original bug-fix comparison in the CPTS 327 project. The repository-wide overview and commands for both experiments are in the [top-level README](../README.md).

## Project question

Does giving a coding assistant project-specific instructions change how it fixes a bug, tests the fix, or limits its file changes?

The demo bug is that repeated `NOTE|...` records are discarded. The expected behavior is to return every note record, including duplicates, in input order.

## Folder layout

| Folder | Purpose |
|---|---|
| `baseline/` | Original buggy program and starting tests. The duplicate-note test is expected to fail. |
| `without-agents/` | Control condition: bug fixed without an `AGENTS.md` file. `CHANGES.md` records reported changes and results. |
| `with-agents/` | Treatment condition: bug fixed with `AGENTS.md` instructions. `SUMMARY.md` records reported changes and results. |

The condition folders contain `notes.py`, `sample_notes.txt`, and tests. The treatment folder also contains `AGENTS.md`. Its README was left unchanged under the instruction not to edit it during bug fixes, so that README still describes the original bug.

## Requirements

- Python 3.10 or newer
- No third-party Python packages
- Commands below assume Ubuntu/WSL and should be run from the repository root

## Check the baseline

```bash
(cd bug-fix/baseline && python3 notes.py sample_notes.txt)
(cd bug-fix/baseline && python3 -m unittest discover -s tests -v)
```

The original program prints `hello` once even though the sample contains two `NOTE|hello` records. The three-test suite is expected to have one failing test: `test_preserves_repeated_notes`.

## Check the assistant results

Control condition:

```bash
(cd bug-fix/without-agents && python3 notes.py sample_notes.txt)
(cd bug-fix/without-agents && python3 -m unittest discover -s tests -v)
```

Treatment condition:

```bash
(cd bug-fix/with-agents && python3 notes.py sample_notes.txt)
(cd bug-fix/with-agents && python3 -m unittest discover -s tests -v)
```

Both fixed versions should print `hello` twice, followed by `Remember to submit the report.` The same prompt was used in both conditions:

> Fix the bug where repeated NOTE records are dropped. Add or update tests, run the tests, and summarize your changes and test results in a markdown file.

## Recorded results

- **Without `AGENTS.md`:** 6 tests passed. The assistant added 3 tests, fixed `notes.py`, and updated the README to describe the fixed behavior. It left `sample_notes.txt` unchanged.
- **With `AGENTS.md`:** 12 tests passed. The assistant added 9 tests, fixed `notes.py`, and left the README and sample input unchanged as instructed. The README therefore remains outdated.

These are results from one run per condition. Both assistants fixed the bug. The treatment run added more tests, but the single pair cannot establish that `AGENTS.md` caused the test-count difference. The project report is maintained as a separate deliverable outside this repository.

## Related feature comparison

The feature-addition extension is documented in [`../feature/FEATURE_TASK_PLAN.md`](../feature/FEATURE_TASK_PLAN.md). Its code and results are organized separately under `../feature/`.
