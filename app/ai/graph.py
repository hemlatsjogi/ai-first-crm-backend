# from typing import TypedDict, Annotated

# from langgraph.graph import StateGraph, END
# from langgraph.graph.message import add_messages

# from langchain_core.messages import (
#     AnyMessage,
#     SystemMessage
# )

# from app.ai.agent import llm


# # Graph state
# class ChatState(TypedDict):
#     messages: Annotated[list[AnyMessage], add_messages]


# # LLM node
# def chatbot(state: ChatState):

#     system_prompt = SystemMessage(
#         content="""
# You are an AI CRM Assistant for pharmaceutical field representatives.

# Your responsibilities:

# 1. Analyze doctor visit notes.
# 2. Summarize sales interactions.
# 3. Suggest next follow-up actions.
# 4. Help representatives manage doctor relationships.
# 5. Recommend CRM tasks.

# Rules:
# - Do not provide medical advice.
# - Do not diagnose patients.
# - Focus on sales, CRM, follow-up and field activities.

# Example:

# Input:
# "Visited Dr Sharma. Discussed diabetes medicine.
# Doctor requested samples."

# Output:
# "Summary:
# Dr Sharma showed interest in diabetes medicine
# and requested product samples.

# Next Action:
# Send samples and schedule follow-up meeting."
# """
#     )


#     messages = [
#         system_prompt
#     ] + state["messages"]


#     response = llm.invoke(messages)


#     return {
#         "messages": [
#             response
#         ]
#     }


# # Create graph
# builder = StateGraph(ChatState)


# # Add node
# builder.add_node(
#     "chatbot",
#     chatbot
# )


# # Starting point
# builder.set_entry_point(
#     "chatbot"
# )


# # End
# builder.add_edge(
#     "chatbot",
#     END
# )


# # Compile graph
# graph = builder.compile()


from typing import Annotated, TypedDict
import operator

from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, AIMessage
from app.ai.agent import llm


class GraphState(TypedDict):
    messages: Annotated[list, operator.add]


def chatbot(state: GraphState):
    response = llm.invoke(state["messages"])

    return {
        "messages": [
            AIMessage(content=response.content)
        ]
    }


builder = StateGraph(GraphState)

builder.add_node("chatbot", chatbot)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

graph = builder.compile()