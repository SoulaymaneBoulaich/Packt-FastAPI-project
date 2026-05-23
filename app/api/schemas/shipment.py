from datetime import datetime

from pydantic import BaseModel, Field
from app.database.models import ShipmentStatus

class ShipmentBase(BaseModel):
    content: str
    weight: float = Field(le=25)
    destination: int

class ShipmentRead(ShipmentBase):
    status: ShipmentStatus
    estimated_delivery: datetime

"""class Order(BaseModel):
    price: int
    title: str
    description: str"""

class ShipmentCreate(ShipmentBase):
    #order: Order
    pass


class ShipmentUpdate(BaseModel):
    status: ShipmentStatus | None = Field(default=None)
    estimated_delivery: datetime | None = Field(default=None)
    

#Enum: is simply like a table of elemnts we only wants it to be 
