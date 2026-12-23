from datetime import date
import os, re

files = os.listdir()
d = date.today()
print(re.match('\d{4}-\d{2}-\d{2}', str(d)))
try:
    os.mkdir(str(d))
    print("Folder created successfully:", d)
except FileExistsError:
    print("Folder is already created")