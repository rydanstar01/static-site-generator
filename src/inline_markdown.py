from textnode import TextType, TextNode
import re

# splits text nodes using delimiters except links and images
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        parts = old_node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"invalid markdown: missing {delimiter}")

        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))
    return new_nodes

# extracts alt text and URLs from images
def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    image_links_and_text = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return image_links_and_text

# extracts anchor text and URLs from links
def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    links_and_text = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return links_and_text

# splits text nodes using images
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images = extract_markdown_images(original_text)
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        for image in images:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown: image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

# splits text nodes using links
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        links = extract_markdown_links(original_text)
        if len(links) == 0:
            new_nodes.append(old_node)
            continue
        for link in links:
            sections = original_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown: link section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

# converts markdown text into inline textnodes
def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, '**', TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, '_', TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, '`', TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


# Test Implementation: shoddy approach
# def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
#     new_nodes = []
#     for old_node in old_nodes:
#         if old_node.text_type != TextType.TEXT:
#             new_nodes.append(old_node)
#             continue
#         extracted_images = extract_markdown_images(old_node.text)
#         remaining = old_node.text
#         for extracted_image in extracted_images:
#             before, after = remaining.split(f"![{extracted_image[0]}]({extracted_image[1]})", maxsplit=1)
#             if len(before) > 0:
#                 new_nodes.append(TextNode(before, TextType.TEXT))
#             new_nodes.append(TextNode(extracted_image[0], TextType.IMAGE, extracted_image[1]))
#             remaining = after
#         if len(remaining) > 0 :
#             new_nodes.append(TextNode(remaining, TextType.TEXT))
#     return new_nodes

# splits text nodes using images

# Test Implementation: shoddy approach
# def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
#     new_nodes = []
#     for old_node in old_nodes:
#         if old_node.text_type != TextType.TEXT:
#             new_nodes.append(old_node)
#             continue
#         extracted_links = extract_markdown_links(old_node.text)
#         remaining = old_node.text
#         for extracted_link in extracted_links:
#             before, after = remaining.split(f"[{extracted_link[0]}]({extracted_link[1]})", maxsplit=1)
#             if len(before) > 0:
#                 new_nodes.append(TextNode(before, TextType.TEXT))
#             new_nodes.append(TextNode(extracted_link[0], TextType.LINK, extracted_link[1]))
#             remaining = after
#         if len(remaining) > 0 :
#             new_nodes.append(TextNode(remaining, TextType.TEXT))
#     return new_nodes


