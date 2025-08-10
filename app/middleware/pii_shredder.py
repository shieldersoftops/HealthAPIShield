"""
PII Shredder middleware for cleaning sensitive information from responses.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from typing import Optional, Callable, Dict, Any
import json
from app.services.pii_shredder import PIIShredderService

class PIIShredderMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        # Get the original response
        response = await call_next(request)
        
        # Skip processing for non-JSON responses or health checks
        if (
            request.url.path == "/health"
            or "application/json" not in response.headers.get("content-type", "")
        ):
            return response
        
        pii_shredder = PIIShredderService()
        
        # Get the response body
        response_body = b""
        async for chunk in response.body_iterator:
            response_body += chunk
        
        # Deserialize the JSON response
        try:
            data = json.loads(response_body)
        except json.JSONDecodeError:
            # If not valid JSON, return the original response
            return Response(
                content=response_body,
                status_code=response.status_code,
                headers=dict(response.headers),
                media_type=response.media_type
            )
        
        # Clean PII from the response data
        cleaned_data = await pii_shredder.clean_pii(data)
        
        # Create a new response with the cleaned data
        return JSONResponse(
            content=cleaned_data,
            status_code=response.status_code,
            headers=dict(response.headers)
        )
