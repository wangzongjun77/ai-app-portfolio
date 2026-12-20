# llm-api-demo "调DeepSeek API 的命令行问答小程序"
## 怎么跑

1. pip install -r requirements.txt
2. 设置环境变量DEEPSEEK_API_KEY（Windows PowerShell: $env:DEEPSEEK_API_KEY="sk-你的key"）
3. python main.py，输入问题，输入 q 退出

## 架构

用户输入 → main.py → requests.post(带 headers/body) → DeepSeek API → resp.json() 解析 → 打印回答
key 走环境变量，不写死在代码里，因为代码要提交到公开仓库



## 我学到什么
- POST vs GET：key 放 headers 不进日志，长文本放 body
- 先看 resp.json() 再取字段：踩过 "message" 少个 s 的 422 坑
- try/except 兜底：网络失败不崩溃，循环能继续