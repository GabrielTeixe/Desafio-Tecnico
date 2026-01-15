from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.Inventory import Inventory
from app.schemas.inventory import InventoryIn
from app.schemas.withdraw import Withdraw
from app.services.inventory_services import ingest_inventory

router = APIRouter(
    prefix="/api",
    tags=["Inventory"]
)


# Ingestão de dados (Pipeline)

@router.post(
    "/ingest",
    summary="Ingestão de dados de estoque",
    description="Recebe dados tratados do pipeline e persiste no banco"
)
def ingest(items: list[InventoryIn], db: Session = Depends(get_db)):
    for item in items:
        ingest_inventory(db, item)
    return {"message": "Dados ingeridos com sucesso"}


# Consultar produtos

@router.get(
    "/inventory",
    summary="Listar produtos",
    description="Retorna todos os produtos cadastrados"
)
def list_inventory(db: Session = Depends(get_db)):
    return db.query(Inventory).all()


# Consultar estoque disponível

@router.get(
    "/stock",
    summary="Consultar estoque disponível",
    description="Retorna produtos com quantidade em estoque"
)
def stock_available(db: Session = Depends(get_db)):
    return db.query(
        Inventory.product_name,
        Inventory.units_in_stock
    ).all()


# Histórico mensal

@router.get(
    "/history",
    summary="Histórico mensal",
    description="Consulta produtos por mês de referência"
)
def history(month: str, db: Session = Depends(get_db)):
    return db.query(Inventory).filter(
        Inventory.reference_month == month
    ).all()


# Registrar saída de produto

@router.post(
    "/withdraw",
    summary="Registrar saída de produto",
    description="Registra a saída de um produto do estoque"
)
def withdraw(data: Withdraw, db: Session = Depends(get_db)):
    product = db.query(Inventory).filter(
        Inventory.product_name == data.product_name
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    if product.units_in_stock < data.quantity:
        raise HTTPException(status_code=400, detail="Estoque insuficiente")

    product.units_in_stock -= data.quantity
    db.commit()

    return {"message": "Saída registrada com sucesso"}
