from sqlalchemy.orm import Session
from app.models.Inventory import Inventory

def ingest_inventory(db: Session, item):
    record = Inventory(**item.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record