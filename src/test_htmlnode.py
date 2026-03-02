from htmlnode import HTMLNode
import unittest

class TestHTMLNode(unittest.TestCase):
    def test_object_create_none(self):
        node = HTMLNode(tag="test_tag", value="test_value", children=["test_children"], props={"key":"value"})
        self.assertHasAttr(node, "tag")
        self.assertHasAttr(node, "value")
        self.assertHasAttr(node, "children")
        self.assertHasAttr(node, "props")
    
    def test_not_implemented(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()
    
    def test_props_to_html(self):
        node = HTMLNode(props = {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), 'href="https://www.google.com" target="_blank"')

