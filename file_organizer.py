import os
import shutil

# Get the current folder
folder_path = os.getcwd()

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav"]
}

# Create folders
for folder in file_types.keys():
    os.makedirs(folder, exist_ok=True)

os.makedirs("Others", exist_ok=True)

# Organize files
for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):

        moved = False

        for folder, extensions in file_types.items():

            if file.lower().endswith(tuple(extensions)):
                shutil.move(file_path, os.path.join(folder, file))
                print(f"Moved: {file} -> {folder}")
                moved = True
                break

        if not moved and file != "file_organizer.py":
            shutil.move(file_path, os.path.join("Others", file))
            print(f"Moved: {file} -> Others")

print("\n✅ Organization completed successfully!")