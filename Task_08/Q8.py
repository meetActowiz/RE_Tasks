from datetime import date, datetime
import os, re

files = os.listdir("D:\Python Test\Task_08")
print(files)
arr_m = []
dd = {}
for i in files:
    if ".html" in i:
        arr = i.split("_")
        i_id = arr[1]
        d = re.search("\d{8}", arr[2]).group()
        d = datetime.strptime(d, "%Y%m%d").date()
        print(i_id, d)
        if (i_id in dd) & (dd[i_id] > d):
            dd[i_id] = d
        else:
            dd[i_id] = d
print(dd)