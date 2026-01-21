from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Schwab API
    schwab_api_key: str = ""
    schwab_api_secret: str = ""
    schwab_callback_url: str = "https://localhost:8000/callback"

    # Application
    environment: str = "development"
    debug: bool = True
    port: int = 8000

    # Database
    database_url: str = "sqlite+aiosqlite:///./portfolio.db"

    # Analytics
    risk_free_rate: float = 4.5  # Annual percentage

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
