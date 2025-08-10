"""
Module containing all FastAPI middleware.
"""
from fastapi import FastAPI
from app.middleware.validator import ValidatorMiddleware
from app.middleware.rate_limiter import RateLimiterMiddleware
from app.middleware.auth import AuthMiddleware
from app.middleware.payload_inspector import PayloadInspectorMiddleware
from app.middleware.pii_shredder import PIIShredderMiddleware
from app.middleware.analytics_logger import AnalyticsLoggerMiddleware

def setup_middleware(app: FastAPI):
    """
    Configure all middleware for the FastAPI application
    """
    # The order of middleware is important
    # It defines the sequence of the shield pipeline
    
    # 1. Log analytics for all requests first
    app.add_middleware(AnalyticsLoggerMiddleware)
    
    # 2. Validator (V Engine)
    app.add_middleware(ValidatorMiddleware)
    
    # 3. Authentication
    app.add_middleware(AuthMiddleware)
    
    # 4. Payload Inspector
    app.add_middleware(PayloadInspectorMiddleware)
    
    # 5. Rate Limiter
    app.add_middleware(RateLimiterMiddleware)
    
    # 6. PII Shredder for responses
    app.add_middleware(PIIShredderMiddleware)
