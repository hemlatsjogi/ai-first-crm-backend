from app.ai.agent import llm
from langchain_core.messages import HumanMessage


response = llm.invoke(
    [
        HumanMessage(
            content="Explain CRM in one sentence"
        )
    ]
)


print(response.content)