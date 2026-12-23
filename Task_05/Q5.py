from datetime import date, datetime, timedelta
import os, re

files = os.listdir("D:\Python Test\Task_05")
print(files)
count = 0
for i in files:
    if re.search("\d{8}", i):
        d = re.search("\d{8}", i).group()
        d = datetime.strptime(d, "%Y%m%d").date()
        diff = (date.today() - d).days
        if diff>7:
            print(f"{i}: {diff} days old")
            count+=1
else:
    print("Total Old Files:", count)

