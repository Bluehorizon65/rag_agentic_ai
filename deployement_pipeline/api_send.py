# sending request to the api

import requests


url="http://127.0.0.1:8000/chat"
query=input("Enter the query:")
response=requests.post(url=url,json={
    "query":query
})
dict1=response.json()

print(dict1["response"])