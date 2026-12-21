from textnode import TextNode, TextType
import os
import shutil

# list recursive directory paths into a single list of filepaths
def list_recursive_filepaths(path):
    filepaths = []
    for entry in os.listdir(path):
        full_path = os.path.join(path, entry)
        if os.path.isfile(full_path):
            filepaths.append(full_path)
        else:
            filepaths.extend(list_recursive_filepaths(full_path))
    return filepaths

# copy files from static to public folder
def copy_static_to_public(static_filepaths, static_dir_path, public_dir_path):
    for static_filepath in static_filepaths:
            rel_path = os.path.relpath(static_filepath, static_dir_path)
            # print("Getting relative path" + rel_path)
            public_filepath = os.path.join(public_dir_path, rel_path)
            # print("Creating public file path for the relative path " + public_filepath)
            os.makedirs(os.path.dirname(public_filepath), exist_ok=True)
            # print("Ensured directory existed: "+ os.path.dirname(public_filepath))
            # print("Started copying...")
            shutil.copy(static_filepath, public_filepath)
            # print("Copying successful...")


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
    # print("Getting recursive filepaths from static directory")
    static_filepaths = list_recursive_filepaths(static_dir_path)
    # print(f">> Operation successful. Got filepaths {static_filepaths}")
    copy_static_to_public(static_filepaths, static_dir_path, public_dir_path)
    

main()