from enum import Enum
from htmlnode import HTMLNode, ParentNode
from inline_markdown import text_to_textnodes, split_nodes_delimiter, TextNode, TextType
from textnode import text_node_to_html_node
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

# convert markdown to block
def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split('\n\n')
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        block = block.strip()
        filtered_blocks.append(block)
    return filtered_blocks

# convert markdown block to block type
def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

# convert text nodes to children html nodes
def text_to_children(markdown: str) -> list[HTMLNode]:
    htmlnodes: list[HTMLNode] = []
    textnodes = text_to_textnodes(markdown)
    for textnode in textnodes:
        htmlnodes.append(text_node_to_html_node(textnode))
    return htmlnodes

# convert paragraph nodes to html nodes
def paragraph_to_html_node(block: str) -> ParentNode:
    block = block.replace("\n", " ")
    htmlnodes = text_to_children(block)
    p_node = ParentNode("p", htmlnodes)
    return p_node

# convert code nodes to html nodes
def code_to_html_node(block: str) -> ParentNode:
    block = block[4:-3]
    node = TextNode(block, TextType.TEXT)
    htmlnode = text_node_to_html_node(node)
    code_node = ParentNode("code", [htmlnode])
    pre_node = ParentNode("pre", [code_node])
    return pre_node

# convert heading nodes to html nodes
def heading_to_html_node(block: str) -> ParentNode:
    level = len(block) - len(block.lstrip("#"))
    block = block[level + 1: ]
    htmlnodes = text_to_children(block)
    heading_node = ParentNode(f"h{level}", htmlnodes)
    return heading_node

# convert quote nodes to html nodes
def quote_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    text = ' '.join(line.lstrip(">").strip(" ") for line in lines)
    html_nodes = text_to_children(text)
    quote_node = ParentNode("blockquote", html_nodes)
    return quote_node

# convert unordered list nodes to html nodes
def unordered_list_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    filtered_lines = [line[2:] for line in lines]
    list_nodes = []
    for line in filtered_lines:
        list_nodes.append(ParentNode("li", text_to_children(line)))
    unordered_list_node = ParentNode("ul", list_nodes)
    return unordered_list_node

# convert ordered list nodes to html nodes
def ordered_list_to_html_node(block: str) -> ParentNode:
    list_nodes = []
    for i, line in enumerate(block.split("\n"), start=1):
        text = line[len(f"{i}. "): ]
        list_nodes.append(ParentNode("li", text_to_children(text)))
    ordered_list_node = ParentNode("ol", list_nodes)
    return ordered_list_node

# convert markdown document into html node
def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    htmlnodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            htmlnode = paragraph_to_html_node(block)
            htmlnodes.append(htmlnode)
        elif block_type == BlockType.CODE:
            htmlnode = code_to_html_node(block)
            htmlnodes.append(htmlnode)
        elif block_type == BlockType.HEADING:
            htmlnode = heading_to_html_node(block)
            htmlnodes.append(htmlnode)
        elif block_type == BlockType.QUOTE:
            htmlnode = quote_to_html_node(block)
            htmlnodes.append(htmlnode)
        elif block_type == BlockType.UNORDERED_LIST:
            htmlnode = unordered_list_to_html_node(block)
            htmlnodes.append(htmlnode)
        elif block_type == BlockType.ORDERED_LIST:
            htmlnode = ordered_list_to_html_node(block)
            htmlnodes.append(htmlnode)
        else:
            raise ValueError(f"unknown block type: {block_type}")
    return ParentNode("div", htmlnodes)


# Test Implementation: shoddy approach
# def block_to_block_type(block: str) -> BlockType:
#     lines = block.split("\n")
#     if re.match(r"^#{1,6}(?!#)\s", block):
#         return BlockType.HEADING
#     if len(lines) > 1 and lines[0] == "```" and lines[-1] == "```":
#         return BlockType.CODE
#     if all(line.startswith(">") for line in lines):
#         return BlockType.QUOTE
#     if all(line.startswith("- ") for line in lines):
#         return BlockType.UNORDERED_LIST
#     if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, 1)):
#         return BlockType.ORDERED_LIST
#     return BlockType.PARAGRAPH