import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from copystatic import copy_static_to_public
from main import main

class TestCopyStatic(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "static"
        self.destination = self.root / "public"
        self.source.mkdir()

    def test_copies_root_and_nested_files(self):
        (self.source / "index.css").write_text("body { margin: 0; }")

        nested = self.source / "images" / "portraits"
        nested.mkdir(parents=True)

        (nested / "sample.bin").write_bytes(b"\x00\xff")

        copy_static_to_public(str(self.source), str(self.destination))

        self.assertEqual(
            (self.destination / "index.css").read_text(),
            "body { margin: 0; }",
        )

        self.assertEqual(
            (self.destination / "images" / "portraits" / "sample.bin").read_bytes(),
            b"\x00\xff",
        )

    def test_preserves_empty_directories(self):
        (self.source / "empty").mkdir()

        copy_static_to_public(str(self.source), str(self.destination))

        copied = self.destination / "empty"
        self.assertTrue(copied.is_dir())
        self.assertEqual(list(copied.iterdir()), [])

    def test_main_removes_stale_output(self):
        (self.source / "fresh.txt").write_text("new")

        self.destination.mkdir()
        (self.destination / "stale.txt").write_text("old")

        content_dir = self.root / "content"
        content_dir.mkdir()

        (content_dir / "index.md").write_text("# Test Title\n\nSome text.")

        (self.root / "template.html").write_text(
            "<html><title>{{ Title }}</title><body>{{ Content }}</body></html>"
        )

        previous_directory = Path.cwd()

        try:
            os.chdir(self.root)
            main()
        finally:
            os.chdir(previous_directory)

        self.assertFalse((self.destination / "stale.txt").exists())

        self.assertEqual(
            (self.destination / "fresh.txt").read_text(),
            "new"
        )

        self.assertIn(
            "<h1>Test Title</h1>",
            (self.destination / "index.html").read_text()
        )




if __name__ == '__main__':
    unittest.main()