"""
Validation models for the validator service.
"""
from pydantic import BaseModel
from typing import Dict, Any, Optional

class ValidationResult(BaseModel):
    """Result of a request validation."""
    is_valid: bool
    geolocation: Dict[str, Any]
    message: str
    error_code: Optional[str] = None
