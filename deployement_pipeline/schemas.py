# schemas

from pydantic import BaseModel,Field


class ChatInput(BaseModel):

    query:str=Field(
        min_length=1,
        max_length=4000
    )

class ChatResponse(BaseModel):

    response:str

