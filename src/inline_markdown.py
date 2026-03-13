from textnode import TextType, TextNode
import re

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
        
            
def extract_markdown_images(text):
    PATTERN = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(PATTERN, text)

def extract_markdown_links(text):
    PATTERN = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(PATTERN, text)
        
def split_nodes_image(old_nodes):
    PATTERN = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    REPLACE_STRING = "!IMAGE_STRING_REPLACE!"
    final_nodes = []
    for node in old_nodes:
        i = 0
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if not images:
            final_nodes.append(node)
            continue
        replaced_string = re.sub(PATTERN, REPLACE_STRING, node.text)
        if replaced_string == REPLACE_STRING:
            final_nodes.append(TextNode(images[i][0], TextType.IMAGE, images[i][1]))
            continue
        text_list = replaced_string.split(REPLACE_STRING)
        for text in text_list:
            if not text:
                continue
            final_nodes.append(TextNode(text,TextType.TEXT))
            if len(text_list) > i + 1:
                final_nodes.append(TextNode(images[i][0], TextType.IMAGE, images[i][1]))
                i += 1
            
    return final_nodes
def split_nodes_link(old_nodes):
    PATTERN = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    REPLACE_STRING = "!LINK_STRING_REPLACE!"
    final_nodes = []
    for node in old_nodes:
        i = 0
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            final_nodes.append(node)
            continue
        replaced_string = re.sub(PATTERN, REPLACE_STRING, node.text)
        if replaced_string == REPLACE_STRING:
            final_nodes.append(TextNode(links[i][0], TextType.LINK, links[i][1]))
            continue
        text_list = replaced_string.split(REPLACE_STRING)

        for text in text_list:
            if not text:
                continue
            final_nodes.append(TextNode(text,TextType.TEXT))
            if len(text_list) > i + 1:
                final_nodes.append(TextNode(links[i][0], TextType.LINK, links[i][1]))
                i += 1
            
    return final_nodes


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    
    nodes = split_nodes_delimiter(nodes, '**', TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, '_', TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, '`', TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes