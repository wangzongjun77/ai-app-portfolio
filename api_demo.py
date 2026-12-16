import os,requests
url="https://api.deepseek.com/chat/completions"
headers={"Content-Type":"application/json",
         "Authorization":"Bearer " + os.environ["DEEPSEEK_API_KEY"]
         }

data={"model": "deepseek-flash",
      "messages":[{"role": "user","content":"用一句话解释什么事RAG"}],
      "stream":False
      }
resp = requests.post(url, headers=headers, json=data)
print(resp.json())#实战中先看返回 调试
print(resp.status_code)
print(resp.json()["choices"][0]["message"]["content"])