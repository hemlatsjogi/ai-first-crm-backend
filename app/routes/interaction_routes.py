from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from langchain_core.messages import HumanMessage

from app.ai.graph import graph
from app.schemas.interaction_schema import InteractionCreate, InteractionUpdate
from app.database.database import SessionLocal
from app.models.interaction import Interaction

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Interaction
@router.post("/interaction")
def create_interaction(
    data: InteractionCreate,
    db: Session = Depends(get_db)
):

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=data.notes)
            ]
        }
    )

    ai_summary = result["messages"][-1].content

    interaction = Interaction(
        hcp_id=data.hcp_id,
        interaction_type=data.interaction_type,
        notes=data.notes,
        summary=ai_summary,
        follow_up=data.follow_up_date if data.follow_up_date else "Follow up after 7 days"
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    return interaction


# Get All Interactions
@router.get("/interaction")
def get_interactions(db: Session = Depends(get_db)):
    return db.query(Interaction).all()


# Get Interaction By ID
@router.get("/interaction/{interaction_id}")
def get_interaction(interaction_id: int, db: Session = Depends(get_db)):
    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction is None:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found"
        )

    return interaction


# Update Interaction
@router.put("/interaction/{interaction_id}")
def update_interaction(
    interaction_id: int,
    data: InteractionUpdate,
    db: Session = Depends(get_db)
):

    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction is None:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found"
        )

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=data.notes)
            ]
        }
    )

    ai_summary = result["messages"][-1].content

    interaction.interaction_type = data.interaction_type
    interaction.notes = data.notes
    interaction.summary = ai_summary

    if data.follow_up_date:
        interaction.follow_up = data.follow_up_date

    db.commit()
    db.refresh(interaction)

    return interaction


# Delete Interaction
@router.delete("/interaction/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):

    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction is None:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found"
        )

    db.delete(interaction)
    db.commit()

    return {
        "message": "Interaction deleted successfully"
    }