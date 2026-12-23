from datetime import date
import os, re

files = os.listdir("D:\Python Test\Task_02")
print(files)
count = 0
for i in files:
    if re.search("\d{5}", i):
        count+=1
        id = re.search("\d{5}", i).group()
        print("Product ID:", id)
else:
    print("Extraction Date:", date.today())
    print("Total Valid Products:", count)