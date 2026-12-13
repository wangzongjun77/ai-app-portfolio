import os
count=0

with open(r'C:\Users\12526\Desktop\新建 文本文档 (2).txt','r',encoding='utf-8') as f:
    for i in f:
        count+=1
        print(i,end='')

print('\n')
print(count)

print(os.path.abspath('.'))