import tempfile
import unittest
from pathlib import Path

from notes import extract_notes, read_notes


class ExtractNotesTests(unittest.TestCase):
    def test_preserves_repeated_notes(self):
        lines = ["NOTE|hello\n", "NOTE|hello\n"]

        self.assertEqual(extract_notes(lines), ["hello", "hello"])

    def test_ignores_non_note_records(self):
        lines = ["TASK|hello\n", "NOTE|keep this\n", "OTHER|world\n"]

        self.assertEqual(extract_notes(lines), ["keep this"])

    def test_preserves_first_seen_order(self):
        lines = ["NOTE|first\n", "NOTE|second\n"]

        self.assertEqual(extract_notes(lines), ["first", "second"])

    def test_preserves_non_adjacent_repeated_notes(self):
        lines = ["NOTE|a\n", "NOTE|b\n", "NOTE|a\n", "NOTE|a\n"]

        self.assertEqual(extract_notes(lines), ["a", "b", "a", "a"])

    def test_repeated_notes_with_non_note_records_between(self):
        lines = ["NOTE|x\n", "TASK|x\n", "NOTE|x\n"]

        self.assertEqual(extract_notes(lines), ["x", "x"])

    def test_read_notes_keeps_repeats_from_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("NOTE|hello\nNOTE|hello\n", encoding="utf-8")

            self.assertEqual(read_notes(path), ["hello", "hello"])


if __name__ == "__main__":
    unittest.main()
