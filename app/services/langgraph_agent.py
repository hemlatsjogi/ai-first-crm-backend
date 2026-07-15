from typing import TypedDict

from langgraph.graph import StateGraph, END
from app.services.groq_service import llm


class CRMState(TypedDict):
    message: str
    response: str


def process_interaction(state: CRMState):
    prompt = f"""
    You are an AI CRM assistant for Healthcare Professionals.

    User Interaction:
    {state["message"]}

    Summarize this interaction in 2-3 lines.
    Also suggest one follow-up action.
    """

    result = llm.invoke(prompt)

    return {
        "message": state["message"],
        "response": result.content
    }


graph = StateGraph(CRMState)

graph.add_node("process", process_interaction)

graph.set_entry_point("process")

graph.add_edge("process", END)

crm_agent = graph.compile()