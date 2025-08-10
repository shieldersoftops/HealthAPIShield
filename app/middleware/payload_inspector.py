"""
Payload Inspector middleware for checking request payloads for security issues.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from typing import Optional, Callable
from app.services.payload_inspector import PayloadInspectorService

class PayloadInspectorMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        # Skip inspection for health check endpoints
        if request.url.path == "/health":
            return await call_next(request)
        
        inspector_service = PayloadInspectorService()
        
        # Get the request body
        body = await request.body()
        
        # Set the body back so it can be read again by route handlers
        async def receive():
            return {"type": "http.request", "body": body}
        
        request._receive = receive
        
        # Inspect the payload
        inspection_result = await inspector_service.inspect_payload(
            body, 
            request.query_params, 
            request.path_params
        )
        
        if not inspection_result.is_safe:
            # Log the security issue
            # Here would be a call to log to analytics
            
            return JSONResponse(
                status_code=400,
                content={
                    "detail": inspection_result.message,
                    "error_code": inspection_result.error_code
                }
            )
        
        # Continue with the request pipeline
        return await call_next(request)
