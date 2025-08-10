"""
Authentication middleware for verifying user credentials against Authentik.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from typing import Optional, Callable
from app.services.auth import AuthService

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        # Skip authentication for health check endpoints
        if request.url.path == "/health":
            return await call_next(request)
        
        auth_service = AuthService()
        
        # Extract token from Authorization header
        auth_header = request.headers.get("Authorization")
        
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse(
                status_code=401,
                content={"detail": "Missing or invalid authentication token"}
            )
        
        token = auth_header.replace("Bearer ", "")
        
        # Authenticate the token
        auth_result = await auth_service.authenticate(token)
        
        if not auth_result.is_authenticated:
            return JSONResponse(
                status_code=401,
                content={
                    "detail": auth_result.message,
                    "error_code": auth_result.error_code
                }
            )
        
        # Set user identity in request state
        request.state.user = auth_result.user
        request.state.session = auth_result.session
        
        # Continue with the request pipeline
        return await call_next(request)
