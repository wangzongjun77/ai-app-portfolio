import requests

x=requests.get('http://httpbin.org/get')
print(x.status_code)
params={'name':'wzj','age':28}
y=requests.get('http://httpbin.org/get',params=params)
print(y.text)
print(y.json())
term=y.json()['args']
print(term)