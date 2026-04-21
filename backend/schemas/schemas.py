from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime
from backend.models.models import RoleEnum, StockStatusEnum, OrderStatusEnum, SplitTypeEnum

class OrganizationBase(BaseModel):
    name: str
    subscription_status: str = "ACTIVE"

class RestaurantBase(BaseModel):
    name: str
    address: Optional[str] = None

class UserBase(BaseModel):
    email: str
    role: RoleEnum

class TableBase(BaseModel):
    table_number: int
    qr_code_uid: Optional[str] = None

class ProductBase(BaseModel):
    name: str
    price: float
    stock_status: StockStatusEnum = StockStatusEnum.IN_STOCK

class OrderItemBase(BaseModel):
    product_id: int
    customer_session_id: Optional[str] = None
    quantity: int = 1

class OrderBase(BaseModel):
    table_id: int
    status: OrderStatusEnum = OrderStatusEnum.PENDING
    total: float = 0.0
    split_type: SplitTypeEnum = SplitTypeEnum.NONE

class OrderItemCreate(OrderItemBase):
    pass

class OrderCreate(OrderBase):
    items: List[OrderItemCreate]

class ProductCreate(ProductBase):
    pass

class OrderItemResponse(OrderItemBase):
    id: int
    order_id: int
    model_config = ConfigDict(from_attributes=True)

class OrderResponse(OrderBase):
    id: int
    restaurant_id: int
    created_at: datetime
    paid_at: Optional[datetime] = None
    items: List[OrderItemResponse] = []
    model_config = ConfigDict(from_attributes=True)

class ProductResponse(ProductBase):
    id: int
    restaurant_id: int
    model_config = ConfigDict(from_attributes=True)
