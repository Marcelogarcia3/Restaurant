from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from backend.models.models import Product
from backend.schemas.schemas import ProductResponse
from backend.core.database import get_db
from backend.core.auth import get_restaurant_id

router = APIRouter()

@router.get("/", response_model=List[ProductResponse])
async def list_products(
    restaurant_id: int = Depends(get_restaurant_id),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Product).filter(Product.restaurant_id == restaurant_id))
    products = result.scalars().all()
    return products
