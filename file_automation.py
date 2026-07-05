# ==========================================================
# Python File Handling & Automation Project
# ----------------------------------------------------------
# This project demonstrates Python file handling by:
# 1. Reading text (.txt) files
# 2. Reading CSV data using Pandas
# 3. Renaming files automatically
# 4. Moving renamed files to another folder
# 5. Creating a log file of all operations
# 6. Handling errors using try-except blocks
# ==========================================================

# Import required libraries
import os                  # File and folder operations
import shutil              # Moving files between folders
import pandas as pd        # Reading CSV files
from datetime import datetime  # Adding timestamp to log file

# ----------------------------------------------------------
# Define project folder paths
# INPUT_FOLDER: Contains original input files
# OUTPUT_FOLDER: Stores processed files
# LOG_FOLDER: Stores the generated log file
# ----------------------------------------------------------
INPUT_FOLDER = "input_files"
OUTPUT_FOLDER = "organized_files"
LOG_FOLDER = "logs"

# Store all performed operations for logging
log_messages = []

print("=" * 55)
print("      PYTHON FILE HANDLING & AUTOMATION PROJECT")
print("=" * 55)

# ----------------------------------------------------------
# Check whether the input folder exists before processing
# ----------------------------------------------------------
if os.path.exists(INPUT_FOLDER):
    print("✅ Input folder found.\n")
else:
    print("❌ Input folder not found.")
    exit()

# ----------------------------------------------------------
# Read all text files from the input folder
# Display their contents on the console
# ----------------------------------------------------------
print("📄 Reading Text Files...\n")

try:
    for file in os.listdir(INPUT_FOLDER):

        if file.endswith(".txt"):

            file_path = os.path.join(INPUT_FOLDER, file)

            with open(file_path, "r") as text_file:
                content = text_file.read()

            print(f"File : {file}")
            print(content)
            print("-" * 40)

            log_messages.append(f"Read TXT : {file}")

except Exception as e:
    print("Error:", e)

# ----------------------------------------------------------
# Read employee information from the CSV file using Pandas
# ----------------------------------------------------------
print("\n📊 Reading CSV File...\n")

try:

    csv_path = os.path.join(INPUT_FOLDER, "employees.csv")

    if os.path.exists(csv_path):

        df = pd.read_csv(csv_path)

        print(df)

        log_messages.append("Read CSV : employees.csv")

    else:
        print("employees.csv not found.")

except Exception as e:
    print("Error:", e)

# ----------------------------------------------------------
# Rename every file by adding the "new_" prefix
# ----------------------------------------------------------
print("\n✏ Renaming Files...\n")

try:

    renamed_files = []

    for file in os.listdir(INPUT_FOLDER):

        old_path = os.path.join(INPUT_FOLDER, file)

        # Skip files that are already renamed
        if file.startswith("new_"):
            continue

        new_name = "new_" + file

        new_path = os.path.join(INPUT_FOLDER, new_name)

        os.rename(old_path, new_path)

        print(f"{file}  ➜  {new_name}")

        renamed_files.append(new_name)

        log_messages.append(f"Renamed : {file} -> {new_name}")

except Exception as e:
    print("Error:", e)

# ----------------------------------------------------------
# Move all renamed files to the organized_files folder
# ----------------------------------------------------------
print("\n📂 Moving Files...\n")

try:

    for file in os.listdir(INPUT_FOLDER):

        source = os.path.join(INPUT_FOLDER, file)

        destination = os.path.join(OUTPUT_FOLDER, file)

        shutil.move(source, destination)

        print(f"Moved : {file}")

        log_messages.append(f"Moved : {file}")

except Exception as e:
    print("Error:", e)

# ----------------------------------------------------------
# Create a log file containing all operations performed
# during the execution of the program
# ----------------------------------------------------------
print("\n📝 Creating Log File...\n")

try:

    log_path = os.path.join(LOG_FOLDER, "log.txt")

    with open(log_path, "w") as log:

        log.write("PYTHON FILE HANDLING & AUTOMATION LOG\n")
        log.write("=" * 50)
        log.write("\n")

        log.write(f"Generated On : {datetime.now()}\n\n")

        for message in log_messages:
            log.write(message + "\n")

    print("✅ Log file created successfully.")

except Exception as e:
    print("Error:", e)

print("\n" + "=" * 55)
print("        PROJECT COMPLETED SUCCESSFULLY")
print("=" * 55)