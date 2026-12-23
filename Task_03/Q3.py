from datetime import datetime, date
import os, re

files = os.listdir("D:\Python Test\Task_03")
print(files)

for i in files:
    if re.search("\.(json|txt|csv)", i):
        new = re.split("[.]", i)
        d = datetime.today()
        s =  d.strftime("%Y%m%d")
        new_file = new[0]+"_"+s+"."+new[1]
        os.rename(i, new_file)
print(os.listdir("D:\Python Test\Task_03"))