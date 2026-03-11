from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    BOLD = "**"
    ITALIC = "_"
    CODE = "`"
    VALID_DELIMITERS = [BOLD, ITALIC, CODE]
    final_nodes = []

    if delimiter not in VALID_DELIMITERS:
        raise ValueError(f'Delimiter: "{delimiter}" not supported. \nOnly {VALID_DELIMITERS} supported!')

    for node in old_nodes:
        if node.text.count(delimiter) % 2 != 0:
            raise ValueError("not correct amount of delimiters")
        
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue
        text_list = node.text.split(delimiter)
        for i, text in enumerate(text_list):
            if text == '':
                continue
            elif i % 2 == 0:
                final_nodes.append(TextNode(text, TextType.TEXT))
            elif i % 2 == 1:
                final_nodes.append(TextNode(text, text_type))
    return final_nodes
        
            
        
        


# The logic is identical, the delimiter and 
# matching text_type are the only thing that changes, 
# e.g. ** for bold, _ for italic, and a backtick for code. 

# node = TextNode("This is text with a `code block` word", TextType.TEXT)
# new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

# [
#     TextNode("This is text with a ", TextType.TEXT),
#     TextNode("code block", TextType.CODE),
#     TextNode(" word", TextType.TEXT),
# ]