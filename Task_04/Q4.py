from datetime import date, datetime
import os, re

files = os.listdir("D:\Python Test\Task_04")
valid_f = []
invalid_f = []

for i in files:
    if re.search("\d{8}",i):
        d = re.search("\d{8}", i).group()
        try:
            d = datetime.strptime(d, "%Y%m%d").date()
            valid_f.append(i)
        except ValueError:
            invalid_f.append(i)
    else:
        invalid_f.append(i)

print("Valid :", valid_f)
print("Invalid :", invalid_f)