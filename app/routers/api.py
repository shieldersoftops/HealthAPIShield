"""
Main API router for the Health API Shield.
"""
from fastapi import APIRouter, Depends, Request, Response, HTTPException
from app.services.client_handler import ClientHandlerService

# Create the API router
api_router = APIRouter(prefix="/medx", tags=["API Gateway"])

@api_router.post("/{path:path}")
async def gateway_endpoint(
    request: Request, 
    path: str,
    client_handler: ClientHandlerService = Depends()
):
    """
    Main API gateway endpoint that handles all client requests.
    
    This endpoint receives the initial request and routes it through the shield pipeline.
    All middleware will have been applied before reaching this handler.
    """
    # Get the request body
    body = await request.body()
    
    # Forward the request to the client backend
    response = await client_handler.handle_request(
        method=request.method,
        path=path,
        headers=dict(request.headers),
        query_params=dict(request.query_params),
        body=body,
        user=request.state.user if hasattr(request.state, "user") else None
    )
    
    # Return the response from the client backend
    return response
