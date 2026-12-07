"""Read NOTE|... records from a text file.

Every NOTE record is returned, including repeated ones.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, Sequence


def extract_notes(lines: Iterable[str]) -> list[str]:
    """Return the text of every NOTE record, in input order.

    Repeated notes are preserved; each NOTE record yields one output item.
    """
    notes: list[str] = []

    for raw_line in lines:
        line = raw_line.rstrip("\r\n")
        if not line.startswith("NOTE|"):
            continue

        note_text = line.split("|", maxsplit=1)[1]
        notes.append(note_text)

    return notes


def read_notes(path: Path) -> list[str]:
    """Read a UTF-8 notes file and return its NOTE records."""
    with path.open("r", encoding="utf-8") as notes_file:
        return extract_notes(notes_file)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print NOTE records from a text file."
    )
    parser.add_argument("file", type=Path, help="path to the input text file")
    parser.add_argument(
        "--count",
        action="store_true",
        help="print the number of NOTE records instead of the notes themselves",
    )
    args = parser.parse_args(argv)

    try:
        notes = read_notes(args.file)
    except OSError as error:
        parser.error(str(error))

    if args.count:
        print(len(notes))
    else:
        for note in notes:
            print(note)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
