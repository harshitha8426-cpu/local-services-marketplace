from pydantic import BaseModel, ConfigDict, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ProviderCreate(ORMModel):
    business_name: str = Field(min_length=2, max_length=160)
    description: str = Field(min_length=10, max_length=5000)
    city: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=2, max_length=100)
    phone: str | None = None


class ProviderOut(ProviderCreate):
    id: int
    average_rating: float
    review_count: int
    is_verified: bool


class ServiceCreate(ORMModel):
    name: str = Field(min_length=2, max_length=160)
    description: str = Field(min_length=5, max_length=5000)
    price: float = Field(gt=0)
    duration_minutes: int = Field(gt=0, le=1440)


class ServiceOut(ServiceCreate):
    id: int
    provider_id: int
    is_active: bool
