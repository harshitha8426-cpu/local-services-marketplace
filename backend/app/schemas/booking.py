from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class SlotCreate(ORMModel):
    starts_at: datetime
    ends_at: datetime


class SlotOut(SlotCreate):
    id: int
    is_booked: bool


class BookingCreate(ORMModel):
    service_id: int
    slot_id: int
    notes: str | None = Field(default=None, max_length=2000)


class BookingOut(ORMModel):
    id: int
    customer_id: int
    provider_id: int
    service_id: int
    slot_id: int
    status: str
    notes: str | None
