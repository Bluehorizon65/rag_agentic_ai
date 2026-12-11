import ollama
import json

# employees database 

employees = {
    "A101": {
        "name": "Arun",
        "mfa": False,
        "antivirus": True
    },
    "A102": {
        "name": "Rahul",
        "mfa": True,
        "antivirus": True
    },
    "A103": {
        "name": "Vijay",
        "mfa": True,
        "antivirus": False
    }
}


# define the tools

def find_employees(name:str)->dict:
    """This function is used to find the employee id based on the name"""
    
    if type(name)!=str:
        return{"error":"The entered id is not string"}
    for ids,data in employees.items():
        if name.lower()==data["name"].lower():
            return{
                "employee_id":ids,
                "name":data["name"]
            }
            
    return{"error":"The employee is not present"}    
    

def check_security(employee_id:str)->dict:
    """This function is used to check the security based on the id"""
    
    if type(employee_id)!=str:
        return{"error":"The entered id is not string"}
    if employee_id not in employees:
        return{"error":"The employee is not present "}
    for ids,data in employees.items():
        if employee_id==ids:
            return {
                "mfa":data["mfa"],
                "antivirus":data["antivirus"]
            }
            


tools_available={
    "find_employees":find_employees,
    "check_security":check_security
}

tools=[find_employees,check_security]

query = input("Enter query: ")

messages = [
    {
        "role": "system",
        "content": """
        You are a cybersecurity investigation agent.

        Use the available tools to investigate employees.
        If you only know the employee name, first find
        the employee ID using find_employees.

        Use the actual employee ID to check security.
        Never invent employee IDs or security information.
        Do not claim an account is completely secure
        based only on MFA and antivirus.
        Report missing information clearly.
        
        Dont not invent the employee ID to check security.
Never invent employee IDs or security information.
Do not claim an account is completely secure based only on MFA and antivirus. Report missing information clearly.

I dont want fake information only give me the real data so please dont invent up data 
        """
    },
    {
        "role": "user",
        "content": query
    }
]





# message loop

max_count=10

for i in range(max_count):
    
    print("step no:",i+1)
    
    # generation
    response=ollama.chat(model="qwen2.5:7b",messages=messages,tools=tools,options={"temperature":0})
    
    print(response.message.content)
    print(response.message.tool_calls)
    
    if response.message.tool_calls:
        response.message.tool_calls=response.message.tool_calls[:1]
    
    messages.append(response.message)
    
    
    if not response.message.tool_calls:
        print("Final response")
        
        print(response.message.content)
        
        break
    
    
    for i in response.message.tool_calls:
        
        tool_name=i.function.name
        arguments=i.function.arguments
        
        
        print("tool used",tool_name)
        print("arguments",arguments)
        
        if tool_name not in tools_available:
            result={"error":"The tool is not available"}
            
        else:
            function_name=tools_available[tool_name]
            result=function_name(**arguments)
            
            
        messages.append({
            "role":"tool",
            "tool_name":tool_name,
            "content":str(result)
        })    
    
