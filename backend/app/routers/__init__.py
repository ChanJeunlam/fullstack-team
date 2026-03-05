from .auth import router as auth_router
from .equipment import router as equipment_router
from .bookings import router as bookings_router

__all__ = ["auth_router", "equipment_router", "bookings_router"]
