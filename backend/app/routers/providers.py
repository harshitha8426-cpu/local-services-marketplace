from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.entities import ProviderProfile, Service
from app.routers.dependencies import current_user
from app.schemas.provider import ProviderCreate, ProviderOut, ServiceCreate, ServiceOut

router = APIRouter(prefix="", tags=["providers"])


@router.get("/providers", response_model=list[ProviderOut])
def search_providers(
    category: str | None = None,
    city: str | None = None,
    q: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    statement = select(ProviderProfile)
    if category:
        statement = statement.where(ProviderProfile.category.ilike(category))
    if city:
        statement = statement.where(ProviderProfile.city.ilike(f"%{city}%"))
    if q:
        statement = statement.where(ProviderProfile.business_name.ilike(f"%{q}%"))
    return db.scalars(statement.offset((page - 1) * page_size).limit(page_size)).all()


@router.get("/providers/{provider_id}", response_model=ProviderOut)
def get_provider(provider_id: int, db: Session = Depends(get_db)):
    provider = db.get(ProviderProfile, provider_id)
    if not provider:
        raise HTTPException(404, "Provider not found")
    return provider


@router.post("/providers/me", response_model=ProviderOut)
def upsert_profile(data: ProviderCreate, user=Depends(current_user), db: Session = Depends(get_db)):
    if user.role != "provider":
        raise HTTPException(403, "Provider role required")
    provider = db.scalar(select(ProviderProfile).where(ProviderProfile.user_id == user.id))
    if provider:
        for key, value in data.model_dump().items():
            setattr(provider, key, value)
    else:
        provider = ProviderProfile(user_id=user.id, **data.model_dump())
        db.add(provider)
    db.commit()
    db.refresh(provider)
    return provider


@router.post("/services", response_model=ServiceOut)
def create_service(data: ServiceCreate, user=Depends(current_user), db: Session = Depends(get_db)):
    if user.role != "provider":
        raise HTTPException(403, "Provider role required")
    provider = db.scalar(select(ProviderProfile).where(ProviderProfile.user_id == user.id))
    if not provider:
        raise HTTPException(400, "Create a provider profile first")
    service = Service(provider_id=provider.id, **data.model_dump())
    db.add(service)
    db.commit()
    db.refresh(service)
    return service


@router.get("/services/provider/{provider_id}", response_model=list[ServiceOut])
def provider_services(provider_id: int, db: Session = Depends(get_db)):
    return db.scalars(select(Service).where(Service.provider_id == provider_id, Service.is_active)).all()
