import unittest
from textnode import TextType, TextNode

class TestTextNode(unittest.TestCase):
    # checks if text node is equal
    def test_eq(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        node2 = TextNode("This is a bold node", TextType.BOLD)
        self.assertEqual(node, node2)

    # checks if text_type property is different
    def test_noteq(self):
        node1 = TextNode("This is a bold node", TextType.BOLD)
        node2 = TextNode("This is a italic node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)

    # checks if url property is None
    def test_urlisNone(self):
        # node with text_type url with no mentioned url
        node = TextNode("This is a url node with no url", TextType.LINK)
        self.assertIsNone(node.url)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()