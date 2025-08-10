"""
Alert models for the alert service.
"""
from pydantic import BaseModel
from typing import Dict, Any, Optional, List

class AlertPayload(BaseModel):
    """Payload for an incoming security alert."""
    alert_type: str
    message: str
    severity: str
    source: str
    details: Optional[Dict[str, Any]] = None
    
class AlertResult(BaseModel):
    """Result of processing an alert."""
    alert_id: str
    status: str
