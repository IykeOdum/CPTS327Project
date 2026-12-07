import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from notes import extract_notes, main, read_notes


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


class CommandLineTests(unittest.TestCase):
    def run_main(self, content, *flags):
        """Run main() on a temp file; return (exit_code, stdout)."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text(content, encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = main([*flags, str(path)])
        return code, buffer.getvalue()

    def test_default_output_is_line_by_line(self):
        content = "NOTE|hello\nNOTE|hello\nTASK|skip\nNOTE|bye\n"

        code, out = self.run_main(content)

        self.assertEqual(code, 0)
        self.assertEqual(out, "hello\nhello\nbye\n")

    def test_count_counts_repeated_notes_separately(self):
        content = "NOTE|hello\nNOTE|hello\nNOTE|hello\n"

        code, out = self.run_main(content, "--count")

        self.assertEqual(code, 0)
        self.assertEqual(out, "3\n")

    def test_count_ignores_non_note_records(self):
        content = "NOTE|a\nTASK|b\nOTHER|c\nNOTE|a\nnote|lower\n"

        _, out = self.run_main(content, "--count")

        self.assertEqual(out, "2\n")

    def test_count_is_zero_when_no_notes(self):
        _, out = self.run_main("TASK|x\n\n", "--count")

        self.assertEqual(out, "0\n")

    def test_count_works_with_empty_file(self):
        _, out = self.run_main("", "--count")

        self.assertEqual(out, "0\n")

    def test_count_counts_empty_note_text(self):
        _, out = self.run_main("NOTE|\nNOTE|x\n", "--count")

        self.assertEqual(out, "2\n")

    def test_count_flag_can_follow_file_argument(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("NOTE|a\nNOTE|a\n", encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                main([str(path), "--count"])

        self.assertEqual(buffer.getvalue(), "2\n")


if __name__ == "__main__":
    unittest.main()
