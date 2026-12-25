import unittest

from gencontent import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_eq(self):
        self.assertEqual(extract_title("# This is a title"), "This is a title")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#    Hello   "), "Hello")

    def test_eq_double(self):
        md = """
# This is a title

# This is a second title that should be ignored
"""
        self.assertEqual(extract_title(md), "This is a title")

    def test_ignores_h2(self):
        md = """
## Not this one

# title
"""
        self.assertEqual(extract_title(md), "title")

    def test_eq_long(self):
        md = """
# title

this is a bunch

of text

- and
- a
- list
"""
        self.assertEqual(extract_title(md), "title")

    def test_none(self):
        with self.assertRaises(ValueError):
            extract_title("no title")


if __name__ == "__main__":
    unittest.main()