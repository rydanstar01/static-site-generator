import os
import sys
import shutil
from copystatic import copy_static_to_docs
from gencontent import generate_pages_recursive

# Dev Comment: we have renamed public directory to docs directory for hosting at GH Pages
static_dir_path = "./static"
docs_dir_path = "./docs"
content_dir_path = "./content"
template_file_path = "./template.html"

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    # print("Deleting docs directory: ")
    if os.path.exists(docs_dir_path):
        shutil.rmtree(docs_dir_path)
    # print("Copying static files to docs directory")
    copy_static_to_docs(static_dir_path, docs_dir_path)
    # print("Generating html pages from markdown files recursively")
    generate_pages_recursive(
        content_dir_path, 
        template_file_path, 
        docs_dir_path, basepath)
    
if __name__ == "__main__":
    main()