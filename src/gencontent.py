from markdown_block import markdown_to_html_node
import os
from pathlib import Path

# extract title from markdown
def extract_title(markdown: str) -> str:
    lines = markdown.split('\n')
    for line in lines:
        if line.startswith('# '):
            header = line[2:].strip()
            return header
    raise ValueError("invalid markdown: missing h1 header")

# generate html page from markdown file
def generate_page(from_path, template_path, dest_path, base_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    with open(from_path, "r") as markdown_file:
        markdown_content = markdown_file.read()
    
    with open(template_path, "r") as template_file:
        template_content = template_file.read()
    
    # print("Extracting markdown content")
    # print(markdown_content)
    # print("Extracting template content")
    # print(template_content)
    
    # print("Generating html content")
    html = markdown_to_html_node(markdown_content).to_html()

    # print("Extracting title")
    title = extract_title(markdown_content)

    # print("Replacing {{ Title }} and {{ Content }}")
    template = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html)

    # print("Replacing href="/ and src="/ with href="{basepath} and src="{basepath})
    template = template.replace('href="/', f'href="{base_path}').replace('src="/', f'src="{base_path}')

    # print("Creating directories and sub-directories if they don't exist")
    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)

    # pprint("Creating html page")
    with open(dest_path, "w") as destination_file:
        destination_file.write(template)

# generate html pages from markdown files recursively by called generate_page() function
def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, base_path: str):
    for path in os.listdir(dir_path_content):
        src_file_path = os.path.join(dir_path_content, path)
        dest_file_path = os.path.join(dest_dir_path, path)
        if os.path.isfile(src_file_path):
            generate_page(src_file_path, template_path, Path(dest_file_path).with_suffix(".html"), base_path)
        else:
            generate_pages_recursive(src_file_path, template_path, dest_file_path, base_path)