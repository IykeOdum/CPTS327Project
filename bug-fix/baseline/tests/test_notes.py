import unittest

from notes import extract_notes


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


if __name__ == "__main__":
    unittest.main()
