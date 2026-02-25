# Bulk File Renaming Scripts

This repository contains two scripts for renaming files:

1. **`serscript.py`** (Serial File Renaming):  
   This script renames files sequentially (e.g., file1, file2, file3) in a given directory.

2. **`randrenscript.py`** (Random File Renaming):  
   This script generates random names for files in a specified folder, ensuring that each file gets a unique name.

## Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shashwatkarna/batchfile-utility-tool.git
   ```

2. **Navigate to the project folder:**
   ```bash
   cd <folder_path>
   ```

### Running the serial renaming script (`serscript.py`):
Set the directory path where the files are located in the script:
```python
directory_path = r"C:\Users\shash\Desktop\specs"
```

Then, run the script:
```bash
python serscript.py
```

### Running the random renaming script (`randrenscript.py`):
Set the folder path for the files inside the script:
```python
folder_path = r"C:\Users\shash\Desktop\specs"
```

Then, run the script:
```bash
python randrenscript.py
```

## Requirements
- Python 3.x

## License
Include your preferred license information here.
