import ollama
import json


model="llama3.2:3b"


messages=[
    
    {
        "role": "system",
        "content":"You are a cybersecurity expert"
    }
]


while True:
    query=input("Enter your query: ")
    # if the user give exit it will break the loop and exit the program
    if query.lower() == "/exit":
        break   
    
    messages.append({
        "role":"user",
        "content":query
    })
    
    response=ollama.chat(model,messages=messages)
    
    print(f"AI response:{response.message.content}")
    
    messages.append({
        "role":"assistant",
        "content":response.message.content
    })
    
    