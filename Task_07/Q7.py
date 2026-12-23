from datetime import datetime, date
import re
count = 0
with open("application.log") as f1:
    for i in f1:
        arr = i.split(" ")
        if str(date.today())==arr[0]:
            if arr[2]=="ERROR":
                print(f"{arr[1]} - {arr[3]} {arr[4]}")
                count+=1

with open("server.log") as f2:
    for i in f2:
        arr = i.split(" ")
        if str(date.today())==arr[0]:
            if arr[2]=="ERROR":
                print(f"{arr[1]} - {arr[3]} {arr[4]}")
                count+=1

print("Total errors -",count)