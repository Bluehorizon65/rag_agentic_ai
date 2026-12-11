import ollama
import json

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


def create_plan(query):

    response = ollama.chat(
        model="qwen2.5:7b",

        messages=[
            {
                "role": "system",
                "content": """
                You are a task planning agent.

                Break the user's cybersecurity request
                into smaller sequential tasks.

                Available capabilities:
                - Find employee ID using name.
                - Check employee security using ID.
                - Retrieve solutions for disabled controls.
                - Generate a report.

                Do not execute tasks.

                Return only a JSON object in this format:

                {
                    "tasks": [
                        "First task",
                        "Second task",
                        "Third task"
                    ]
                }
                """
            },
            {
                "role": "user",
                "content": query
            }
        ],

        format="json",

        options={"temperature": 0}
    )

    plan = json.loads(response.message.content)

    return plan["tasks"]


def execute_plan(query,tasks):
    
    messages=[
        {
            "role":"system",
            "content":"""
            
            You are a cybersecurity execution agent.

            Execute the given plan using available tools.

            Follow the tasks in order.

            Use actual results from previous tool calls.

            Retrieve solutions only for disabled controls.

            Never invent employee IDs or tool results.

            Call one tool at a time.

            Generate the final report after execution.
            
            """
            
        },
        
        {
            "role":"user",
            "content":json.dumps({
                "original_query":query,
                "tasks":tasks
            })
            
        }
        
    ]
    
    
    max_count=10
    
    for i in range(max_count):
        response=ollama.chat(messages=messages,model="qwen2.5:7b",options={"temperature":0},tools=tools)

        if response.message.tool_calls:
            response.message.tool_calls=response.message.tool_calls[:1]
            
        if not response.message.tool_calls:
            return response.message.content
        
        messages.append(response.message) 
        for i in response.message.tool_calls:
            print(i.function.arguments)
            print(i.function.name)
                
            tool_name=i.function.name    
            arguments=i.function.arguments
            
            if tool_name in available_tools:
                function_name=available_tools[tool_name]
                result=function_name(**arguments)
            else:
                result={"error":"Unknow tool usage detected"}
            messages.append({
                                "role":"tool",
                                "tool_name":tool_name,
                                "content":json.dumps(result)
                            })
    return "maxium loop usage"


query=input("Enter the query:")

# make the tasks

val=create_plan(query)

for i in val:
    print(i)
    
# execute the task

print(execute_plan(query,val))


    
