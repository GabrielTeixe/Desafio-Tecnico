from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True)
    reference_month = Column(String)
    category = Column(String)
    product_name = Column(String)
    units_sold = Column(Integer)
    units_in_stock = Column(Integer)
    unit_price = Column(Float)

engine = create_engine("sqlite:///inventory.db")
SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)