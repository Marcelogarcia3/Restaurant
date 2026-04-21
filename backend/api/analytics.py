from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func
from datetime import datetime, date

from backend.models.models import Order, OrderItem, Product, OrderStatusEnum
from backend.core.database import get_db
from backend.core.auth import get_restaurant_id, check_permissions

router = APIRouter()

@router.get("/summary")
async def get_analytics_summary(
    _=Depends(check_permissions("ADMIN")),
    restaurant_id: int = Depends(get_restaurant_id),
    db: AsyncSession = Depends(get_db)
):
    # Total revenue for the current day
    today = date.today()
    revenue_result = await db.execute(
        select(func.sum(Order.total))
        .filter(Order.restaurant_id == restaurant_id)
        .filter(func.date(Order.created_at) == today)
        .filter(Order.status == OrderStatusEnum.PAID)
    )
    total_revenue = revenue_result.scalar() or 0.0

    # Table turnover rate (avg time from created to paid)
    turnover_result = await db.execute(
        select(func.avg(
            func.extract('epoch', Order.paid_at) - func.extract('epoch', Order.created_at)
        ))
        .filter(Order.restaurant_id == restaurant_id)
        .filter(Order.paid_at.isnot(None))
    )
    avg_turnover_seconds = turnover_result.scalar() or 0.0
    turnover_rate_minutes = avg_turnover_seconds / 60

    # Top 3 products
    top_products_result = await db.execute(
        select(Product.name, func.sum(OrderItem.quantity).label('total_sold'))
        .join(OrderItem, Product.id == OrderItem.product_id)
        .join(Order, OrderItem.order_id == Order.id)
        .filter(Order.restaurant_id == restaurant_id)
        .group_by(Product.id)
        .order_by(func.sum(OrderItem.quantity).desc())
        .limit(3)
    )
    top_products = [{"name": row[0], "sold": row[1]} for row in top_products_result.all()]

    return {
        "total_revenue_today": total_revenue,
        "avg_turnover_minutes": round(turnover_rate_minutes, 2),
        "top_products": top_products
    }
