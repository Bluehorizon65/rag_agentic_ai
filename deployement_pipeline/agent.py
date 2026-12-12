# agent code 


from ollama import Client # client is used to send request to the ollama local server
from config import MODELNAME,OLLAMA_HOST


client=Client(
    host=OLLAMA_HOST,
    timeout=120.0
)


def run_agent(query:str)->str:

    messages=[

        {

            "role":"system",
            "content":"Your a python developer so help out the user with python related doubts"
        },

        {

            "role":"user",
            "content":query
        }
    ]

    response=client.chat(model=MODELNAME,messages=messages)

    return response["message"]["content"]
