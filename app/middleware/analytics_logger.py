"""
Analytics Logger middleware for recording request/response metrics.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from typing import Optional, Callable
import time
from app.services.analytics import AnalyticsService

class AnalyticsLoggerMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        # Start timing the request
        start_time = time.time()
        
        # Collect request metadata
        metadata = {
            "timestamp": start_time,
            "client_ip": request.client.host,
            "method": request.method,
            "path": request.url.path,
            "query_params": dict(request.query_params),
            "headers": dict(request.headers)
        }
        
        # Process the request
        response = await call_next(request)
        
        # Calculate request duration
        duration = time.time() - start_time
        
        # Add response metadata
        metadata.update({
            "status_code": response.status_code,
            "duration": duration,
            "response_headers": dict(response.headers)
        })
        
        # Add user info if available
        if hasattr(request.state, "user") and request.state.user:
            metadata["user_id"] = request.state.user.id
        
        # Add geolocation if available
        if hasattr(request.state, "geolocation") and request.state.geolocation:
            metadata["geolocation"] = request.state.geolocation
        
        # Log the request asynchronously
        analytics_service = AnalyticsService()
        await analytics_service.log_request(metadata)
        
        return response
