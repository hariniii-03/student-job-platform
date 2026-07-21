"""
Centralized settings for the whole backend.
Every other file should import `settings` from here instead of
reading os.environ directly — this keeps configuration in one place.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # --- Database ---
    DATABASE_URL: str

    # --- Auth / JWT ---
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # --- CORS ---
    FRONTEND_ORIGIN: str = "http://localhost:5173"

    # --- App ---
    ENVIRONMENT: str = "development"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Import this single instance everywhere: `from app.core.config import settings`
settings = Settings()
