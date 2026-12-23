from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine
from app.models import entities
from app.routers.auth import router as auth_router
from app.routers.providers import router as provider_router
from app.routers.marketplace import router as marketplace_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Local Services Marketplace API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(provider_router, prefix="/api/v1")
app.include_router(marketplace_router, prefix="/api/v1")


@app.get("/health")
def health():
    return {"status": "ok"}
