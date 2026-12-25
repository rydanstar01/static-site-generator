import os
import shutil
from copystatic import copy_static_to_public
from gencontent import generate_pages_recursive

static_dir_path = "./static"
public_dir_path = "./public"
content_dir_path = "./content"
template_file_path = "./template.html"

def main():
    # print("Deleting public directory: ")
    if os.path.exists(public_dir_path):
        shutil.rmtree(public_dir_path)
    # print("Copying static files to public directory")
    copy_static_to_public(static_dir_path, public_dir_path)
    # print("Generating html pages from markdown files recursively")
    generate_pages_recursive(
        content_dir_path, 
        template_file_path, 
        public_dir_path)
    
if __name__ == "__main__":
    main()