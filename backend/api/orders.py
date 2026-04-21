from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import json
from typing import List

from backend.models.models import Order, OrderItem, Table, Product
from backend.schemas.schemas import OrderCreate, OrderResponse
from backend.core.database import get_db
from backend.core.auth import get_restaurant_id
from backend.core.redis import get_redis

router = APIRouter()

@router.post("/", response_model=OrderResponse)
async def create_order(
    order_in: OrderCreate,
    restaurant_id: int = Depends(get_restaurant_id),
    db: AsyncSession = Depends(get_db),
    redis = Depends(get_redis)
):
    table_result = await db.execute(select(Table).filter(Table.id == order_in.table_id, Table.restaurant_id == restaurant_id))
    table = table_result.scalars().first()
    if not table:
        raise HTTPException(status_code=403, detail="Table not found or does not belong to this restaurant.")

    for item in order_in.items:
        product_result = await db.execute(select(Product).filter(Product.id == item.product_id, Product.restaurant_id == restaurant_id))
        product = product_result.scalars().first()
        if not product:
            raise HTTPException(status_code=403, detail=f"Product {item.product_id} not found or does not belong to this restaurant.")

    new_order = Order(
        restaurant_id=restaurant_id,
        table_id=order_in.table_id,
        status=order_in.status,
        total=order_in.total,
        split_type=order_in.split_type
    )
    db.add(new_order)
    await db.flush()

    for item in order_in.items:
        new_item = OrderItem(
            order_id=new_order.id,
            product_id=item.product_id,
            customer_session_id=item.customer_session_id,
            quantity=item.quantity
        )
        db.add(new_item)

    await db.commit()
    await db.refresh(new_order, ['items'])

    channel = f"kds_restaurant_{restaurant_id}"
    message = {
        "event": "new_order",
        "order_id": new_order.id,
        "table_id": new_order.table_id,
        "status": new_order.status
    }
    await redis.publish(channel, json.dumps(message))

    return new_order
