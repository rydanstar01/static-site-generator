import unittest
from markdown_block import markdown_to_blocks, block_to_block_type, markdown_to_html_node, BlockType

class TestMarkdownHTML(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading_block_type(self):
        self.assertEqual(block_to_block_type("# heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### small heading"), BlockType.HEADING)

    def test_heading_too_many_hashes(self):
        self.assertEqual(block_to_block_type("####### too deep"), BlockType.PARAGRAPH)

    def test_heading_no_space(self):
        self.assertEqual(block_to_block_type("#heading"), BlockType.PARAGRAPH)

    def test_code_block_type(self):
        block = "```\nprint('hi')\nx = 1\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_unclosed(self):
        block = "```\nprint('hi')"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_quote_block_type(self):
        block = "> line one\n> line two"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_no_space(self):
        block = ">line one\n>line two"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_with_bad_line(self):
        block = "> line one\nline two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_unordered_list_block_type(self):
        block = "- one\n- two\n- three"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_missing_space(self):
        block = "- one\n-two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_block_type(self):
        block = "1. one\n2. two\n3. three"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_wrong_start(self):
        block = "2. one\n3. two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_skipped_number(self):
        block = "1. one\n3. two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraph_block_type(self):
        block = "just some plain text\nacross two lines"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraphs_html_conversion(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock_html_conversion(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
        
    def test_heading_html_conversion(self):
        md = """
## A **bold** title

###### Tiny heading
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>A <b>bold</b> title</h2><h6>Tiny heading</h6></div>",
        )

    def test_quotes_html_conversion(self):
        md = """
> The **best** time to plant a tree
> was twenty years ago.
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>The <b>best</b> time to plant a tree was twenty years ago.</blockquote></div>")
        
    def test_unordered_list_html_conversion(self):
        md = """
- Pack the **map**
- Bring _water_
- Check the `compass`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Pack the <b>map</b></li><li>Bring <i>water</i></li><li>Check the <code>compass</code></li></ul></div>",
        )


    def test_unordered_list_keeps_leading_dash_html_conversion(self):
        md = """
- -5 degrees tonight
- Pack a jacket
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>-5 degrees tonight</li><li>Pack a jacket</li></ul></div>",
        )

    def test_ordered_list_html_conversion(self):
        md = "\n".join(f"{n}. Step **{n}**" for n in range(1, 11))
        node = markdown_to_html_node(md)
        items = "".join(f"<li>Step <b>{n}</b></li>" for n in range(1, 11))
        self.assertEqual(node.to_html(), f"<div><ol>{items}</ol></div>")

if __name__ == "__main__":
    unittest.main()