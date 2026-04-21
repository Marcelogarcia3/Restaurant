from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api import orders, products, analytics, ws
from backend.core.database import engine
from backend.models.models import Base

app = FastAPI(title="SyncroTable API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(orders.router, prefix="/api/orders", tags=["Orders"])
app.include_router(products.router, prefix="/api/products", tags=["Products"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(ws.router, prefix="/ws", tags=["WebSockets"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SyncroTable API"}
