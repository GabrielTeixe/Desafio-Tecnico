from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    reference_month = Column(String)
    category = Column(String)
    product_name = Column(String)
    units_sold = Column(Integer)
    units_in_stock = Column(Integer)
    unit_price = Column(Float)