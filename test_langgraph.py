from app.services.langgraph_agent import crm_agent

result = crm_agent.invoke(
    {
        "message": "Doctor prescribed a new diabetes medicine and requested follow-up after one week."
    }
)

print(result["response"])