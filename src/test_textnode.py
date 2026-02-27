import unittest

from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_url_none(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertIsNone(node.url)

    def test_url_none(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://www.example.com")
        repr_result = "TextNode(This is a text node, bold, https://www.example.com)"
        self.assertEqual(node.__repr__(), repr_result)
    
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_full_eq(self):
        node = TextNode("This is a text node", TextType("text"), "https://www.example.com")
        node2 = TextNode("This is a text node", TextType("text"), "https://www.example.com")
        self.assertEqual(node, node2)

    def test_neq_text_type(self):
        node = TextNode("This is a text node", TextType.LINK,)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
    
    def test_neq_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)


    if __name__ == "__main__":
        unittest.main()
