from htmlnode import HTMLNode, LeafNode

html_node = HTMLNode("a", "Click me!", None, {"href": "https://www.google.com"})
leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})

print(html_node)
print(leaf_node)