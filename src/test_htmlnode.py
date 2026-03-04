from htmlnode import HTMLNode, LeafNode
import unittest

class TestHTMLNode(unittest.TestCase):
    def test_html_create_none(self):
        node = HTMLNode()
        self.assertHasAttr(node, "tag")
        self.assertHasAttr(node, "value")
        self.assertHasAttr(node, "children")
        self.assertHasAttr(node, "props")
    
    def test_html_not_implemented(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()
    
    def test_html_props_to_html(self):
        node = HTMLNode(props = {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), 'href="https://www.google.com" target="_blank"')

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        leaf_node = LeafNode("p", "Hello, world!")
        self.assertEqual(leaf_node.to_html(), "<p>Hello, world!</p>")
    
    def test_repr(self):
        leaf_node = LeafNode("a", "Click me!")
        repr_result = 'LeafNode(tag=a, value=Click me!, props=None)'
        self.assertEqual(leaf_node.__repr__(), repr_result)
    

    def test_leaf_create(self):
        leaf_node = LeafNode(tag="test_tag", value="test_value", props={"key":"value"})
        self.assertHasAttr(leaf_node, "tag")
        self.assertHasAttr(leaf_node, "value")
        self.assertHasAttr(leaf_node, "props")
    
    def test_leaf_value_error(self):
        leaf_node = LeafNode(tag = None, value = None)
        with self.assertRaises(ValueError):
            leaf_node.to_html()
    
    def test_leaf_props_to_html(self):
        leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(leaf_node.props_to_html(), 'href="https://www.google.com"')

    def test_leaf_to_html_with_props(self):
        leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        leaf_with_props_string = leaf_node.to_html()
        self.assertEqual(leaf_with_props_string, '<a href="https://www.google.com">Click me!</a>')





if __name__ == "__main__":
    unittest.main()