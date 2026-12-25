import os
import shutil

# copy files from static to public folder
def copy_static_to_public(src_dir_path: str, dest_dir_path: str) -> None:
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    for filename in os.listdir(src_dir_path):
        src_file_path = os.path.join(src_dir_path, filename)
        dest_file_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(src_file_path):
            print(f"Copying {src_file_path} -> {dest_file_path}")
            shutil.copy(src_file_path, dest_file_path)
        else:
            copy_static_to_public(src_file_path, dest_file_path)