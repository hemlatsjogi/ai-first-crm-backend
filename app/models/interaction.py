from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.database import Base


class Interaction(Base):
    __tablename__ = "interaction"

    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcp.id"))
    interaction_type = Column(String(50))
    notes = Column(String)
    summary = Column(String)
    follow_up = Column(String)