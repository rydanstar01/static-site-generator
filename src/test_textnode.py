import unittest
from textnode import TextType, TextNode, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    # checks if text node is equal
    def test_text_node_equality(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        node2 = TextNode("This is a bold node", TextType.BOLD)
        self.assertEqual(node, node2)

    # checks if text_type property is different
    def test_text_node_inequality(self):
        node1 = TextNode("This is a bold node", TextType.BOLD)
        node2 = TextNode("This is a italic node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)

    # checks if url property is None
    def test_url_defaults_to_none(self):
        # node with text_type url with no mentioned url
        node = TextNode("This is a url node with no url", TextType.LINK)
        self.assertIsNone(node.url)

    def test_text_node_to_html_node(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()