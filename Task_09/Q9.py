from datetime import datetime
import os, re

files = os.listdir("D:\Python Test\Task_09")
dates = []
str_d = []
missing = []
m_count = 0
a_count = 0

for i in files:
    if re.search("\d{8}", i):
        d = re.search("\d{8}", i).group()
        str_d.append(d)
        d = datetime.strptime(d, "%Y%m%d").date()
        dates.append(d)
last = max(dates)
first = min(dates)
for j in range(int(first.strftime("%Y%m%d")), int(last.strftime("%Y%m%d"))+1):
    if str(j) not in str_d:
        missing.append(f"report_{j}.csv")
        m_count+=1
    else:
        a_count+=1

print("Start date:",first)
print("End date:",last)
print("Missing Reports:")
for k in missing:
    print(k)
print("Expected Reports:",a_count+m_count)
print("Available Reports:",a_count)
print("Missing Reports:",m_count)
