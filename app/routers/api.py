from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas import InventoryIn
from app.database import get_db
from app.models.Inventory import Inventory

router = APIRouter(prefix="/api", tags=["Inventory"])

@router.post("/ingest")
def ingest_inventory(
    items: List[InventoryIn],
    db: Session = Depends(get_db)
):
    for item in items:
        record = Inventory(**item.dict())
        db.add(record)

    db.commit()

    return {"message": "Dados ingeridos com sucesso"}

@router.get("/inventory")
def list_inventory(db: Session = Depends(get_db)):
    return db.query(Inventory).all()
