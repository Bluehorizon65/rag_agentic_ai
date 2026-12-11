import ollama
import json


# define the functions for the tools

# add function
def add(a:int,b:int)->int:
    """Add two numbers"""
    return a+b

# multiply function
def mul(a:int, b:int)->int:
    """Multiply two numbers"""
    return a*b


tool_list={
    "add": add, # key is the name of the tool and value is the function that implements this tool.
    "mul": mul # same as above but for another tool."
}


query=input("Enter query: ") # get input from user to execute a specific tool in the list.
messages=[
    { 
        "system":"Your a agent who is responsible to assist the user at time , use the tools if you need to carry out the task",
        "role":"user",
        "content":query
    }
]

response=ollama.chat(model="llama3.2:3b",messages=messages,tools=[add,mul])
print(response.message.content)
print(response.message.tool_calls)
for i in response.message.tool_calls:
    print(i.function.name)
    print(i.function.arguments)

if response.message.tool_calls:
    for i in response.message.tool_calls:
        arguments=i.function.arguments
        
        for key,value in arguments.items():
            arguments[key]=int(value)
        
        function_name=tool_list[i.function.name]
        result=function_name(**arguments)
        print(result)

