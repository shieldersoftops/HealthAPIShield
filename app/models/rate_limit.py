"""
Rate limit models for the rate limiter service.
"""
from pydantic import BaseModel

class RateLimitResult(BaseModel):
    """Result of a rate limit check."""
    is_allowed: bool
    message: str
    retry_after: int
