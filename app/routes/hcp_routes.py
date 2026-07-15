from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.hcp import HCP

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/hcp")
def create_hcp(name: str, hospital: str, speciality: str, db: Session = Depends(get_db)):
    hcp = HCP(
        name=name,
        hospital=hospital,
        speciality=speciality
    )

    db.add(hcp)
    db.commit()
    db.refresh(hcp)

    return hcp


@router.get("/hcp")
def get_hcp(db: Session = Depends(get_db)):
    return db.query(HCP).all()