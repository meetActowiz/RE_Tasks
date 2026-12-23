from datetime import date, datetime, timedelta
import os, re

files = os.listdir("D:\Python Test\Task_06")
print(files)
p = "D:\Python Test\Task_06"
for i in files:
    if re.search("\d{8}", i):
        d = re.search("\d{8}", i).group()
        d = datetime.strptime(d, "%Y%m%d").date()
        month = d.strftime("%B")
        if os.path.exists(p + "\\" + str(d.year)):
            if os.path.exists(p + "\\" + str(d.year) + "\\" + month):
                os.replace(p+"\\"+i ,p + "\\" + str(d.year) + "\\" + month + "\\"+i)
            else:
                os.mkdir(p + "\\" + str(d.year) + "\\" + month)
                if os.path.exists(p + "\\" + str(d.year) + "\\" + month):
                    os.replace(p+"\\"+i ,p + "\\" + str(d.year) + "\\" + month + "\\" + i)
        else:
            os.mkdir(p + "\\" + str(d.year))
            if os.path.exists(p + "\\" + str(d.year) + "\\" + month):
                os.replace(p+"\\"+i ,p + "\\" + str(d.year) + "\\" + month + "\\"+i)
            else:
                os.mkdir(p + "\\" + str(d.year) + "\\" + month)
                if os.path.exists(p + "\\" + str(d.year) + "\\" + month):
                    os.replace(p+"\\"+i ,p + "\\" + str(d.year) + "\\" + month + "\\" + i)