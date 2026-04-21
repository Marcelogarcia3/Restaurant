import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os
import sys

# Ensure backend imports work if run from project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.models import Base, Organization, Restaurant, Product, Table
from backend.core.database import DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def seed_data():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        # Create Organization
        org = Organization(name="Global Foods Inc.")
        session.add(org)
        await session.commit()

        # Create Restaurants
        rest1 = Restaurant(org_id=org.id, name="Downtown Grill", address="123 Main St")
        rest2 = Restaurant(org_id=org.id, name="Uptown Bistro", address="456 High St")
        session.add_all([rest1, rest2])
        await session.commit()

        # Create Tables
        tables = [Table(restaurant_id=rest1.id, table_number=i) for i in range(1, 6)]
        tables += [Table(restaurant_id=rest2.id, table_number=i) for i in range(1, 6)]
        session.add_all(tables)

        # Create Products (Menu)
        menu_items = [
            ("Classic Burger", 12.99), ("Cheese Pizza", 14.99), ("Caesar Salad", 9.99),
            ("Grilled Chicken", 15.99), ("Steak Frites", 24.99), ("Pasta Carbonara", 16.99),
            ("Fish Tacos", 13.99), ("French Fries", 4.99), ("Chocolate Cake", 6.99),
            ("Craft Beer", 7.99)
        ]
        products = [Product(restaurant_id=rest1.id, name=name, price=price) for name, price in menu_items]
        products += [Product(restaurant_id=rest2.id, name=name, price=price) for name, price in menu_items]
        session.add_all(products)

        await session.commit()
        print("Seed data inserted successfully.")

if __name__ == "__main__":
    asyncio.run(seed_data())
