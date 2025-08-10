"""
Core configuration settings for the application.
"""
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings."""
    
    # API configuration
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    
    # Backend service URL
    BACKEND_URL: str = os.getenv("BACKEND_URL", "http://localhost:8080")
    
    # Authentication settings
    AUTHENTIK_URL: str = os.getenv("AUTHENTIK_URL", "http://localhost:9000")
    AUTHENTIK_CLIENT_ID: str = os.getenv("AUTHENTIK_CLIENT_ID", "")
    AUTHENTIK_CLIENT_SECRET: str = os.getenv("AUTHENTIK_CLIENT_SECRET", "")
    
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./healthshield.db")
    
    # Redis for rate limiting
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # Rate limiting defaults
    DEFAULT_RATE_LIMIT: int = 100  # requests per minute
    DEFAULT_BURST_LIMIT: int = 20   # concurrent requests
    
    # Geolocation settings
    GEOLOCATION_DB_PATH: str = os.getenv("GEOLOCATION_DB_PATH", "./geoip/GeoLite2-City.mmdb")
    BLOCKED_COUNTRIES: list = []
    
    # PII field configuration
    PII_FIELDS: list = [
        "ssn", "social_security", "dob", "date_of_birth", "birth_date",
        "phone", "phone_number", "address", "email", "patient_id",
        "medical_record_number", "mrn", "first_name", "last_name",
        "credit_card", "credit_card_number", "cc_number", "passport",
        "driver_license", "license_number", "national_id"
    ]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create global settings object
settings = Settings()
