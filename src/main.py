from textnode import TextNode, TextType
import os
import shutil

# copy files from static to public folder
def copy_static_to_public(src_dir_path, dst_dir_path):
    os.makedirs(dst_dir_path, exist_ok=True)
    for entry in os.listdir(src_dir_path):
        src_file_path = os.path.join(src_dir_path, entry)
        dst_file_path = os.path.join(dst_dir_path, entry)
        if os.path.isfile(src_file_path):
            print(f"Copying {src_file_path} -> {dst_file_path}")
            shutil.copy(src_file_path, dst_file_path)
        else:
            copy_static_to_public(src_file_path, dst_file_path)

def main():
    # node = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    # print(node)
    current_path = os.getcwd()
    # print("Getting current path" + current_path)
    static_dir_path = os.path.join(current_path, 'static')
    # print("Getting static dir path" + static_dir_path)
    public_dir_path = os.path.join(current_path, 'public')
    # print("Getting public dir path" + public_dir_path)
    # print("Deleting existing folders in public dir path: ")
    if os.path.exists(public_dir_path):
        shutil.rmtree(public_dir_path)
        # print(">> Deletion successful...")
    copy_static_to_public(static_dir_path, public_dir_path)
    

main()