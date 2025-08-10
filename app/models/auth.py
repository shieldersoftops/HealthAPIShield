"""
Authentication models for the auth service.
"""
from pydantic import BaseModel
from typing import Dict, Any, Optional, List

class User(BaseModel):
    """User model representing an authenticated user."""
    id: str
    username: str
    roles: List[str]
    
class Session(BaseModel):
    """Session model for tracking user sessions."""
    id: str
    expires_at: Optional[int] = None

class AuthResult(BaseModel):
    """Result of an authentication attempt."""
    is_authenticated: bool
    user: Optional[User] = None
    session: Optional[Session] = None
    message: str
    error_code: Optional[str] = None
