from datetime import datetime, date
import os, re

dd = str(date.today())
dd = dd.replace("-", "")
print(dd)

files = os.listdir("D:\Python Test\Task_10")
print(files)
a_count = 0
f_count = 0
t_count = 0
v_count = 0
i_count = 0
n_count = 0
p = "D:\Python Test\Task_10"
for i in files:
    fp1 = p + "\\" + i
    if os.path.isdir(i):
        n_file = os.listdir(fp1)
        for j in n_file:
            if dd in j:

                if re.search("_\d*_\d{8}", j):
                    n_count+=1
                    if "amazon" in j:
                        a_count += 1
                    elif "flipkart" in j:
                        f_count+=1
            if re.search("_\d*_\d{8}", j):
                v_count += 1

            fp2 = fp1 + "\\" + j
            if os.path.isdir(fp2):
                fp2 = fp1 + "\\" + j
                sub_file = os.listdir(fp2)
                t_count+=len(sub_file)
                for k in sub_file:
                    if re.search("_\d*_", k):
                        v_count += 1
            else:
                t_count+=1


print("Extraction Date:",date.today())
print("Total Files:",t_count)
print("Valid Files:",v_count)
print("Invalid Files:",t_count-v_count)
print("Today's Files:",n_count)
print("Old Files:",v_count - n_count)

print("Amazon:",a_count)
print("Flipkart:",f_count)

f = open(f"summary_{dd}.txt", 'w')
f.write("Extraction Date     :"+str(date.today()))
f.write("Total Files:"+str(t_count))
f.write("Valid Files:"+str(v_count))
f.write("Invalid Files:"+str((t_count-v_count)))
f.write("Today's Files:"+str(n_count))
f.write("Old Files:"+str((v_count - n_count)))
f.write("Amazon:"+str(a_count))
f.write("Flipkart:"+str(f_count))
f.close()
