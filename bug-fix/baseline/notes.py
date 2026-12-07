"""Read NOTE|... records from a text file.

This initial version intentionally contains a bug for the CPTS 327 project:
it removes repeated notes. The comparison experiment will ask a coding
assistant to fix this code with and without AGENTS.md instructions.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable


def extract_notes(lines: Iterable[str]) -> list[str]:
    """Return the text of NOTE records, preserving their first-seen order.

    BUG (intentional): the ``seen`` check drops repeated note text. The
    desired behavior for the experiment is to preserve every NOTE record.
    """
    notes: list[str] = []
    seen: set[str] = set()

    for raw_line in lines:
        line = raw_line.rstrip("\r\n")
        if not line.startswith("NOTE|"):
            continue

        note_text = line.split("|", maxsplit=1)[1]
        if note_text in seen:
            continue

        seen.add(note_text)
        notes.append(note_text)

    return notes


def read_notes(path: Path) -> list[str]:
    """Read a UTF-8 notes file and return its NOTE records."""
    with path.open("r", encoding="utf-8") as notes_file:
        return extract_notes(notes_file)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print NOTE records from a text file."
    )
    parser.add_argument("file", type=Path, help="path to the input text file")
    args = parser.parse_args()

    try:
        notes = read_notes(args.file)
    except OSError as error:
        parser.error(str(error))

    for note in notes:
        print(note)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
