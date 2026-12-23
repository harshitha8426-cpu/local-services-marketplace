import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "sqlite+pysqlite:///./marketplace.db")
    jwt_secret: str = os.getenv("JWT_SECRET", "local-development-secret-change-me")
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 60
    cors_origins: str = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
