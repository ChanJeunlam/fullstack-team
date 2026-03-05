from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class EquipmentStatus(str, Enum):
    AVAILABLE = "available"
    IN_USE = "in_use"
    MAINTENANCE = "maintenance"

class EquipmentBase(BaseModel):
    name: str
    type: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    location: Optional[str] = None

class EquipmentCreate(EquipmentBase):
    status: EquipmentStatus = EquipmentStatus.AVAILABLE

class EquipmentUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None
    status: Optional[EquipmentStatus] = None
    category: Optional[str] = None
    location: Optional[str] = None

class EquipmentResponse(EquipmentBase):
    id: int
    status: EquipmentStatus

    class Config:
        from_attributes = True
