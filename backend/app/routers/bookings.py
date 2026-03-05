from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from ..database import get_db
from ..models.booking import Booking, BookingStatus
from ..models.user import User
from ..schemas.booking import BookingCreate, BookingUpdate, BookingResponse
from .auth import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["Bookings"])

def check_booking_conflict(db: Session, equipment_id: int, start_time: datetime, end_time: datetime, exclude_id: Optional[int] = None):
    query = db.query(Booking).filter(
        Booking.equipment_id == equipment_id,
        Booking.status.in_([BookingStatus.APPROVED, BookingStatus.IN_PROGRESS]),
        Booking.start_time < end_time,
        Booking.end_time > start_time
    )
    if exclude_id:
        query = query.filter(Booking.id != exclude_id)
    return query.first()

@router.get("/", response_model=List[BookingResponse])
def get_bookings(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Booking)
    if status:
        query = query.filter(Booking.status == status)
    return query.offset(skip).limit(limit).all()

@router.get("/mine", response_model=List[BookingResponse])
def get_my_bookings(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.query(Booking).filter(Booking.user_id == current_user.id).offset(skip).limit(limit).all()

@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.post("/", response_model=BookingResponse)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check for conflicts
    conflict = check_booking_conflict(db, booking.equipment_id, booking.start_time, booking.end_time)
    if conflict:
        raise HTTPException(status_code=400, detail="Time slot already booked")

    # Auto-approve for admins and researchers
    initial_status = BookingStatus.APPROVED if current_user.role in ["admin", "researcher"] else BookingStatus.PENDING

    db_booking = Booking(
        user_id=current_user.id,
        **booking.dict(),
        status=initial_status
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: int,
    booking: BookingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not db_booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    # Only the owner or admin can update
    if db_booking.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    for field, value in booking.dict(exclude_unset=True).items():
        setattr(db_booking, field, value)

    db.commit()
    db.refresh(db_booking)
    return db_booking

@router.post("/{booking_id}/approve", response_model=BookingResponse)
def approve_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    # Check for conflicts
    conflict = check_booking_conflict(db, booking.equipment_id, booking.start_time, booking.end_time, exclude_id=booking_id)
    if conflict:
        raise HTTPException(status_code=400, detail="Time slot already booked")

    booking.status = BookingStatus.APPROVED
    db.commit()
    db.refresh(booking)
    return booking

@router.post("/{booking_id}/reject", response_model=BookingResponse)
def reject_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    booking.status = BookingStatus.REJECTED
    db.commit()
    db.refresh(booking)
    return booking

@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if booking.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    booking.status = BookingStatus.CANCELLED
    db.commit()
    return {"message": "Booking cancelled"}
