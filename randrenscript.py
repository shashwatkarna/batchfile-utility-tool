import os
import random
import string

def generate_random_string(length=8):
    """Generate a random string of fixed length."""
    letters = string.ascii_letters
    return ''.join(random.choice(letters) for _ in range(length))

def rename_files(directory):
    """Rename files in the specified directory to random strings."""
    files = os.listdir(directory)
    for filename in files:
        # Get the file extension
        file_ext = os.path.splitext(filename)[1]
        
        # Generate a random filename
        new_filename = generate_random_string() + file_ext
        
        # Rename the file
        os.rename(os.path.join(directory, filename), os.path.join(directory, new_filename))
        print(f"Renamed {filename} to {new_filename}")

# Replace 'directory_path' with the path of the directory containing the files you want to rename
directory_path = r"C:\Users\shash\Desktop\specs"

rename_files(directory_path)
