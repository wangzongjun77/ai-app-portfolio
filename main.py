import os,requests

def ask(question):
    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ["DEEPSEEK_API_KEY"]
    }
    data= {
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": question}],
        "stream": False
    }
    resp = requests.post(url, headers=headers, json=data,timeout=30)
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]

while True:
    q=input("请问(输入q退出)：")
    if q == 'q':
        break
    try:
        print("AI：",ask(q))
    except Exception as e:
        print("出错了",e)