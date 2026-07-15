# from fastapi import APIRouter
# from pydantic import BaseModel

# from app.services.langgraph_agent import crm_agent

# router = APIRouter()


# class ChatRequest(BaseModel):
#     message: str


# @router.post("/ai/chat")
# def chat(request: ChatRequest):
#     result = crm_agent.invoke(
#         {
#             "message": request.message
#         }
#     )

#     return {
#         "response": result["response"]
#     }

from fastapi import APIRouter
from pydantic import BaseModel
from langchain_core.messages import HumanMessage

from app.ai.graph import graph

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/ai/chat")
def chat(request: ChatRequest):

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=request.message)
            ]
        }
    )

    return {
        "reply": result["messages"][-1].content
    }