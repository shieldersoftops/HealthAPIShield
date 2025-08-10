"""
Validator middleware for checking IP geolocation, blacklists, etc.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from typing import Optional, Callable
from app.services.validator import ValidatorService

class ValidatorMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        validator_service = ValidatorService()
        
        # Extract client IP from the request
        client_ip = request.client.host
        
        # Validate the request
        validation_result = await validator_service.validate_request(client_ip)
        
        if not validation_result.is_valid:
            # Request validation failed, return error response
            return JSONResponse(
                status_code=403,
                content={
                    "detail": validation_result.message,
                    "error_code": validation_result.error_code
                }
            )
        
        # Add geolocation metadata to request state
        request.state.geolocation = validation_result.geolocation
        
        # Continue with the request pipeline
        return await call_next(request)
