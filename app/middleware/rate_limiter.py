"""
Rate Limiter middleware for controlling request throughput and concurrency.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from typing import Optional, Callable
from app.services.rate_limiter import RateLimiterService

class RateLimiterMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        # Skip rate limiting for health check endpoints
        if request.url.path == "/health":
            return await call_next(request)
        
        rate_limiter = RateLimiterService()
        
        # Get client identifier (user ID or API key)
        client_id = None
        if hasattr(request.state, "user") and request.state.user:
            client_id = request.state.user.id
        else:
            # Fallback to IP address if no user is authenticated
            client_id = request.client.host
        
        # Check if request is allowed
        rate_limit_result = await rate_limiter.check_rate_limit(client_id, request.url.path)
        
        if not rate_limit_result.is_allowed:
            return JSONResponse(
                status_code=429,
                content={
                    "detail": rate_limit_result.message,
                    "retry_after": rate_limit_result.retry_after
                },
                headers={"Retry-After": str(rate_limit_result.retry_after)}
            )
        
        # Continue with the request pipeline
        return await call_next(request)
