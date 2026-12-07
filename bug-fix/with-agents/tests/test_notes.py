import tempfile
import unittest
from pathlib import Path

from notes import extract_notes, read_notes

PROJECT_DIR = Path(__file__).resolve().parent.parent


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

    def test_preserves_many_repeats(self):
        lines = ["NOTE|same\n"] * 4

        self.assertEqual(extract_notes(lines), ["same"] * 4)

    def test_preserves_non_adjacent_repeats_in_input_order(self):
        lines = ["NOTE|a\n", "NOTE|b\n", "NOTE|a\n", "NOTE|c\n", "NOTE|b\n"]

        self.assertEqual(extract_notes(lines), ["a", "b", "a", "c", "b"])

    def test_repeats_separated_by_non_note_records(self):
        lines = ["NOTE|hello\n", "TASK|hello\n", "NOTE|hello\n"]

        self.assertEqual(extract_notes(lines), ["hello", "hello"])

    def test_repeated_empty_notes_are_preserved(self):
        lines = ["NOTE|\n", "NOTE|\n"]

        self.assertEqual(extract_notes(lines), ["", ""])

    def test_pipe_characters_in_note_text_are_kept(self):
        lines = ["NOTE|a|b\n", "NOTE|a|b\n"]

        self.assertEqual(extract_notes(lines), ["a|b", "a|b"])

    def test_handles_crlf_and_missing_trailing_newline(self):
        lines = ["NOTE|x\r\n", "NOTE|x"]

        self.assertEqual(extract_notes(lines), ["x", "x"])

    def test_empty_input_returns_empty_list(self):
        self.assertEqual(extract_notes([]), [])


class ReadNotesTests(unittest.TestCase):
    def test_sample_file_keeps_repeated_note(self):
        notes = read_notes(PROJECT_DIR / "sample_notes.txt")

        self.assertEqual(
            notes, ["hello", "hello", "Remember to submit the report."]
        )

    def test_reads_repeats_from_utf8_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text(
                "NOTE|café\nTASK|skip\nNOTE|café\n", encoding="utf-8"
            )

            self.assertEqual(read_notes(path), ["café", "café"])


if __name__ == "__main__":
    unittest.main()
