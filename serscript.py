import os

def rename_files(folder_path):
    files = os.listdir(folder_path)
    files.sort()

    for index, file_name in enumerate(files):
        file_path = os.path.join(folder_path, file_name)
        _, extension = os.path.splitext(file_name)
        new_name = f"{index+1}{extension}"

        old_path = os.path.join(folder_path, file_name)
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        print(f"Renamed {file_name} to {new_name}")

folder_path = r"C:\Users\shash\Desktop\specs"

rename_files(folder_path)
