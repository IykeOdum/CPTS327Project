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


class MainCliTests(unittest.TestCase):
    def run_main(self, content, *flags):
        """Write content to a temp file, run main(), return (code, stdout)."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text(content, encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = main([str(path), *flags])
        return code, buffer.getvalue()

    def test_default_output_is_line_by_line(self):
        code, out = self.run_main("NOTE|a\nTASK|x\nNOTE|b\n")

        self.assertEqual(code, 0)
        self.assertEqual(out, "a\nb\n")

    def test_default_output_keeps_repeats(self):
        _, out = self.run_main("NOTE|hello\nNOTE|hello\n")

        self.assertEqual(out, "hello\nhello\n")

    def test_count_counts_repeated_notes_separately(self):
        code, out = self.run_main("NOTE|hello\nNOTE|hello\nNOTE|hello\n", "--count")

        self.assertEqual(code, 0)
        self.assertEqual(out, "3\n")

    def test_count_ignores_non_note_records(self):
        _, out = self.run_main(
            "NOTE|a\nTASK|a\nOTHER|NOTE|b\nNOTE|a\n", "--count"
        )

        self.assertEqual(out, "2\n")

    def test_count_with_no_notes_prints_zero(self):
        _, out = self.run_main("TASK|a\n", "--count")

        self.assertEqual(out, "0\n")

    def test_count_on_empty_file_prints_zero(self):
        _, out = self.run_main("", "--count")

        self.assertEqual(out, "0\n")

    def test_count_flag_may_precede_file_argument(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("NOTE|a\nNOTE|a\n", encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                main(["--count", str(path)])

        self.assertEqual(buffer.getvalue(), "2\n")

    def test_count_on_sample_file(self):
        sample = Path(__file__).resolve().parent.parent / "sample_notes.txt"
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            main([str(sample), "--count"])

        self.assertEqual(buffer.getvalue(), "3\n")


if __name__ == "__main__":
    unittest.main()
