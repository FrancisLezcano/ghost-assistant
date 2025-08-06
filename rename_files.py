import os

folder = "."
i = 0

for filename in os.listdir(folder):
    if filename.endswith(".txt") and not filename.startswith("file_"):
        new_name = f"file_{i}.txt"

        # Loop to make sure the new file name doesn't already exist
        while os.path.exists(new_name):
            i += 1
            new_name = f"file_{i}.txt"

        os.rename(filename, new_name)
        print(f"{filename} -> {new_name}")
        i += 1

