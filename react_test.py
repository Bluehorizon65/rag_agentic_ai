# react method 
import ollama
import json


# Employee database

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


# find the employees

def find_employees(name:str)->dict:
    """Find the employee_id of the employees based on the employee name"""
    for id,values in employees.items():
        if values["name"].lower()==name.lower():
            return{
                "employee_id":id,
                "name":values["name"]
            }    
    return{
        "error":"Employee not found"
    } 
    
def check_security(employee_id:str)->dict:
    """Check the security status of the employee to based on the employee id
    The status is checked for mfa and antivirus
    """
    
    if employee_id not in employees:
        return{"error":"Invalid employee id"}
    
    for id,values in employees.items():
        if id==employee_id:
            return{
                "employee_id":id,
                "mfa":values["mfa"],
                "antivirus":values["antivirus"]
            }

def security_solution(issue:str)->dict:
    """Suggests security solutions if the issues are related to mfa or antivirus"""
    solutions={
        "mfa":"Turn on multifactor authentication using authenticator",
        "antivirus":"Install antivirus software and turn on real time protection"
    }
    
    if issue not in solutions:
        return {"error":"Unknown issue cant find any solutions"}
    
    return{
        "issue":issue,
        "solution":solutions[issue]
    }


tools=[find_employees,check_security,security_solution]
available_tools={
    "find_employees":find_employees,
    "check_security":check_security,
    "security_solution":security_solution
}

query=input("Enter the query:")



# messages
messages=[
    {
        "role":"system",
        "content":"""
        You are a cybersecurity investigation agent.

        Follow the ReAct approach:

        1. Decide what information is required.
        2. Call the appropriate tool.
        3. Observe the tool result.
        4. Decide the next action based on that result.

        Investigation rules:

        - Find the employee ID using their name.
        - Check security using the actual employee ID.
        - If MFA is False, retrieve a solution for mfa.
        - If antivirus is False, retrieve a solution
          for antivirus.
        - Do not recommend solutions for enabled controls.
        - Call one tool at a time.
        - Never simulate tool execution.
        - Only use actual tool results.
        - Give the final report after the investigation.
        """
        
    },{
        
        "role":"user",
        "content":query
        
    }
    
]



# loop

max_count=10



for i in range(max_count):
    response=ollama.chat(model="qwen2.5:7b",messages=messages,tools=tools,options={"temperature":0})
    
    print(response.message.content)
    
    print(response.message.tool_calls)
    
    
    
    if response.message.tool_calls:
        response.message.tool_calls=response.message.tool_calls[:1]

    else:
        print(response.message.content)
        break
    messages.append(response.message)
    
    for i in response.message.tool_calls:
        print(i.function.arguments)
        print(i.function.name)
        
        if i.function.name in available_tools:
            functions=available_tools[i.function.name]
            arguments=i.function.arguments
            
            result=functions(**arguments)
          
        else:
            result={"error":"The tool does not exist"}
        messages.append({
                        "role":"tool",
                        "tool_name":i.function.name,
                        "content":json.dumps(result)
                    })
    