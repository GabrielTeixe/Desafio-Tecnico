from fastapi import FastAPI
from app.database import engine, Base
from app.routers import api, inventory
from fastapi.responses import RedirectResponse

app = FastAPI(
    title="Inventory Management API",
    description="API para ingestão e consulta de estoque de produtos",
    version="1.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(api.router)
app.include_router(inventory.router)

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


