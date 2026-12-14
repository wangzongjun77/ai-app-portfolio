import json

s={'name':"张三","age":18,"city":"深圳"}
data1=json.dumps(s,ensure_ascii=False)
print(data1)
data2=json.loads(data1)
print(data2)
print("data2['name']:",data2['name'])