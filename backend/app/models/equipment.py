from sqlalchemy import Column, Integer, String, Text, Enum
from sqlalchemy.orm import relationship
from ..database import Base
import enum

class EquipmentStatus(str, enum.Enum):
    AVAILABLE = "available"
    IN_USE = "in_ase"
    MAINTENANCE = "maintenance"

class Equipment(Base):
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50))
    description = Column(Text)
    status = Column(Enum(EquipmentStatus), default=EquipmentStatus.AVAILABLE, nullable=False)
    category = Column(String(50))
    location = Column(String(100))

    # Relationships
    bookings = relationship("Booking", back_populates="equipment", lazy="selectin")
