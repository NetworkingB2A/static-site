from htmlnode import HTMLNode, LeafNode, ParentNode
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

class TestParentNode(unittest.TestCase):
    def test_parent_value_error_tag(self):
        parent_node = ParentNode(tag = None, children=['temp'])
        with self.assertRaises(ValueError):
            parent_node.to_html()
    def test_parent_value_error_children(self):
        parent_node = ParentNode(tag = "p", children=None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_many_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_headings(self):
        node = ParentNode(
            "h2",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<h2><b>Bold text</b>Normal text<i>italic text</i>Normal text</h2>",
        )


if __name__ == "__main__":
    unittest.main()