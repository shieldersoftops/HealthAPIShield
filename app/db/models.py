"""
Database models for the application.
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, JSON
from sqlalchemy.orm import relationship
import datetime
from app.db.database import Base

class RequestLog(Base):
    """Model for storing request logs."""
    __tablename__ = "request_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    client_ip = Column(String(50))
    method = Column(String(10))
    path = Column(String(255))
    status_code = Column(Integer)
    duration = Column(Integer)  # in milliseconds
    user_id = Column(String(50), nullable=True)
    country = Column(String(50), nullable=True)
    city = Column(String(50), nullable=True)
    
class SecurityEvent(Base):
    """Model for storing security events."""
    __tablename__ = "security_events"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    event_type = Column(String(50))
    severity = Column(String(20))
    client_ip = Column(String(50), nullable=True)
    user_id = Column(String(50), nullable=True)
    message = Column(Text)
    details = Column(JSON, nullable=True)
