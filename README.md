# Python File Handling & Automation

## Project Overview

This project demonstrates Python file handling and automation by performing common file operations such as reading text and CSV files, renaming files, moving them to another folder, and generating a log file. It also implements exception handling to ensure the program runs safely even if errors occur.

---

## Objectives

- Understand Python file handling.
- Automate common file operations.
- Read and process CSV files using Pandas.
- Implement exception handling using try-except.
- Generate logs for performed operations.

---

## Features

- Read text (.txt) files
- Read CSV files using Pandas
- Automatically rename files
- Move files to another folder
- Generate a log file
- Handle errors using try-except blocks

---

## Technologies Used

- Python 3.x
- Pandas
- os
- shutil
- datetime

---

## Project Structure

```text
Python_File_Handling_Automation/
│
├── file_automation.py
├── requirements.txt
├── README.md
│
├── input_files/
│   ├── employees.csv
│   ├── notes.txt
│   └── report.txt
│
├── organized_files/
│
└── logs/
    └── log.txt
```

---

## Project Workflow

1. Check whether the input folder exists.
2. Read all text files from the input folder.
3. Read employee data from the CSV file using Pandas.
4. Rename all files by adding the **new_** prefix.
5. Move the renamed files to the **organized_files** folder.
6. Generate a **log.txt** file containing all performed operations.

---

## Expected Output

After running the program, it will:

- Read all text files.
- Display employee data from the CSV file.
- Rename the files.
- Move the renamed files to the organized folder.
- Create a log file recording all operations.

---

## How to Run

### Install the required dependency

```bash
pip install -r requirements.txt
```

### Run the project

```bash
python file_automation.py
```

---

## Requirements

The required Python package is listed in **requirements.txt**.

```text
pandas
```

---

## Author

Developed as part of a Python File Handling & Automation internship task.