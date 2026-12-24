from datetime import datetime
import os
import re

folder_path = r"D:\Python Test\Task_08"
files = os.listdir(folder_path)
print(files)

l_files = {}
d_files = []

duplicate_folder = os.path.join(folder_path, "duplicates")
os.makedirs(duplicate_folder, exist_ok=True)

for i in files:
    r = re.search(r"product_(\d+)_(\d{8})\.html$", i)
    if r:
        pid = r.group(1)
        dd = r.group(2)
        file_date = datetime.strptime(dd, "%Y%m%d")

        if pid in l_files:
            old_date = l_files[pid][1]
            if file_date > old_date:
                d_files.append(l_files[pid][0])
                l_files[pid] = (i, file_date)
            else:
                d_files.append(i)
        else:
            l_files[pid] = (i, file_date)

for j in d_files:
    old_path = os.path.join(folder_path, j)
    new_path = os.path.join(duplicate_folder, j)
    os.replace(old_path, new_path)

for a1 in l_files:
    print(l_files[a1][0])
for a2 in d_files:
    print(a2)

print("Total Unique Products:", len(l_files))
print("Total Duplicate Files:", len(d_files))
