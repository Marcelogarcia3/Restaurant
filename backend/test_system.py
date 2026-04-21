import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
import sys
import os

# Add root to pythonpath
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.main import app
from backend.core.database import engine
from backend.models.models import Base, Organization, Restaurant, Table, Product

@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.mark.asyncio
async def test_create_order_with_split_billing():
    from sqlalchemy.ext.asyncio import AsyncSession
    from sqlalchemy.orm import sessionmaker
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as session:
        org = Organization(id=1, name="Test Org")
        session.add(org)
        await session.commit()

        rest = Restaurant(id=1, org_id=1, name="Test Rest")
        session.add(rest)
        await session.commit()

        table = Table(id=1, restaurant_id=1, table_number=5)
        session.add(table)
        await session.commit()

        prod = Product(id=1, restaurant_id=1, name="Burger", price=10.0)
        session.add(prod)
        await session.commit()

    from backend.api.orders import get_redis
    class MockRedis:
        async def publish(self, channel, message):
            pass

    app.dependency_overrides[get_redis] = lambda: MockRedis()

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/api/orders/", json={
            "table_id": 1,
            "status": "PENDING",
            "total": 10.50,
            "split_type": "BY_ITEM",
            "items": [
                {
                    "product_id": 1,
                    "customer_session_id": "cust-abc",
                    "quantity": 1
                }
            ]
        }, headers={"X-Restaurant-ID": "1"})

    assert response.status_code == 200
    res_json = response.json()
    assert res_json["split_type"] == "BY_ITEM"
    assert res_json["items"][0]["customer_session_id"] == "cust-abc"

@pytest.mark.asyncio
async def test_analytics():
    from sqlalchemy.ext.asyncio import AsyncSession
    from sqlalchemy.orm import sessionmaker
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as session:
        org = Organization(id=1, name="Test Org")
        session.add(org)
        await session.commit()

        rest = Restaurant(id=1, org_id=1, name="Test Rest")
        session.add(rest)
        await session.commit()

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/analytics/summary", headers={"X-Restaurant-ID": "1"})

    assert response.status_code == 200
    assert "total_revenue_today" in response.json()
