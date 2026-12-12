from fastapi import FastAPI,HTTPException
from agent import run_agent
from schemas import ChatInput,ChatResponse


app=FastAPI()

@app.get("/")

def home():
    return{
        "message":"home page of server"
    }

@app.get("/health")
def health():
    return{
        "status":"the server is active"

    }
@app.post("/chat",response_model=ChatResponse)
def chat(request:ChatInput):

    try:
        input_query=request.query
        result=run_agent(input_query)

        return ChatResponse(
            response=result
        )
    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=500,
            detail="Cant process the request"
        )


