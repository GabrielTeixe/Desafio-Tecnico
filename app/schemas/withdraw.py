from pydantic import BaseModel

class Withdraw(BaseModel):
    product_name: str
    quantity: int
