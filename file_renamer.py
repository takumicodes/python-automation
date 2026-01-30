import os

folder = input("Enter folder path: ")
prefix = input("Enter new name prefix: ")

files = os.listdir(folder)

for i, filename in enumerate(files, start=1):
    old_path = os.path.join(folder, filename)
    new_name = f"{prefix}_{i}{os.path.splitext(filename)[1]}"
    new_path = os.path.join(folder, new_name)
    os.rename(old_path, new_path)

print("Renaming completed.")
