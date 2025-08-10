"""
Inspection models for the payload inspector service.
"""
from pydantic import BaseModel
from typing import Optional

class InspectionResult(BaseModel):
    """Result of a payload inspection."""
    is_safe: bool
    message: str
    error_code: Optional[str] = None
