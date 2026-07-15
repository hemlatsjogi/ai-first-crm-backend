from pydantic import BaseModel


class InteractionCreate(BaseModel):
    hcp_id: int
    interaction_type: str
    notes: str
    follow_up_date: str | None = None


class InteractionUpdate(BaseModel):
    interaction_type: str
    notes: str
    follow_up_date: str | None = None