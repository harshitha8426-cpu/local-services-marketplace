from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.entities import AvailabilitySlot, Booking, ProviderProfile, Review, Service
from app.routers.dependencies import current_user
from app.schemas.booking import SlotCreate, SlotOut, BookingCreate, BookingOut
from app.schemas.review import ReviewCreate, ReviewOut

router = APIRouter(tags=["marketplace"])


@router.post("/availability", response_model=SlotOut)
def create_slot(data: SlotCreate, user=Depends(current_user), db: Session = Depends(get_db)):
    if user.role != "provider":
        raise HTTPException(403, "Provider role required")
    provider = db.scalar(select(ProviderProfile).where(ProviderProfile.user_id == user.id))
    if not provider:
        raise HTTPException(400, "Create a provider profile first")
    if data.ends_at <= data.starts_at:
        raise HTTPException(400, "ends_at must be after starts_at")
    slot = AvailabilitySlot(provider_id=provider.id, starts_at=data.starts_at, ends_at=data.ends_at)
    db.add(slot)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(409, "That availability slot already exists")
    db.refresh(slot)
    return slot


@router.get("/availability/provider/{provider_id}", response_model=list[SlotOut])
def available_slots(provider_id: int, db: Session = Depends(get_db)):
    return db.scalars(select(AvailabilitySlot).where(
        AvailabilitySlot.provider_id == provider_id,
        AvailabilitySlot.is_booked == False,
        AvailabilitySlot.starts_at > datetime.utcnow(),
    ).order_by(AvailabilitySlot.starts_at)).all()


@router.post("/bookings", response_model=BookingOut)
def create_booking(data: BookingCreate, user=Depends(current_user), db: Session = Depends(get_db)):
    if user.role != "customer":
        raise HTTPException(403, "Customer role required")
    slot = db.get(AvailabilitySlot, data.slot_id)
    service = db.get(Service, data.service_id)
    if not slot or slot.is_booked:
        raise HTTPException(409, "Slot is unavailable")
    if not service or service.provider_id != slot.provider_id:
        raise HTTPException(400, "Service does not belong to this provider")
    slot.is_booked = True
    booking = Booking(
        customer_id=user.id,
        provider_id=slot.provider_id,
        service_id=service.id,
        slot_id=slot.id,
        notes=data.notes,
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/bookings", response_model=list[BookingOut])
def list_bookings(user=Depends(current_user), db: Session = Depends(get_db)):
    if user.role == "customer":
        statement = select(Booking).where(Booking.customer_id == user.id)
    elif user.role == "provider":
        provider = db.scalar(select(ProviderProfile).where(ProviderProfile.user_id == user.id))
        if not provider:
            return []
        statement = select(Booking).where(Booking.provider_id == provider.id)
    else:
        statement = select(Booking)
    return db.scalars(statement.order_by(Booking.created_at.desc())).all()


@router.patch("/bookings/{booking_id}/status", response_model=BookingOut)
def update_booking_status(booking_id: int, status: str, user=Depends(current_user), db: Session = Depends(get_db)):
    allowed = {"pending", "accepted", "declined", "completed", "cancelled"}
    if status not in allowed:
        raise HTTPException(400, "Invalid booking status")
    booking = db.get(Booking, booking_id)
    if not booking:
        raise HTTPException(404, "Booking not found")
    if user.role == "customer" and booking.customer_id != user.id:
        raise HTTPException(403, "Not your booking")
    if user.role == "provider":
        provider = db.scalar(select(ProviderProfile).where(ProviderProfile.user_id == user.id))
        if not provider or booking.provider_id != provider.id:
            raise HTTPException(403, "Not your booking")
    if status == "cancelled":
        slot = db.get(AvailabilitySlot, booking.slot_id)
        if slot:
            slot.is_booked = False
    booking.status = status
    db.commit()
    db.refresh(booking)
    return booking


@router.post("/reviews", response_model=ReviewOut)
def create_review(data: ReviewCreate, user=Depends(current_user), db: Session = Depends(get_db)):
    booking = db.get(Booking, data.booking_id)
    if not booking or booking.customer_id != user.id:
        raise HTTPException(403, "Completed booking required")
    if booking.status != "completed":
        raise HTTPException(400, "Booking must be completed before review")
    if db.scalar(select(Review).where(Review.booking_id == booking.id)):
        raise HTTPException(409, "Booking already reviewed")
    review = Review(booking_id=booking.id, customer_id=user.id, provider_id=booking.provider_id,
                    rating=data.rating, comment=data.comment)
    db.add(review)
    provider = db.get(ProviderProfile, booking.provider_id)
    if provider:
        total = provider.average_rating * provider.review_count
        provider.review_count += 1
        provider.average_rating = round((total + data.rating) / provider.review_count, 2)
    db.commit()
    db.refresh(review)
    return review
