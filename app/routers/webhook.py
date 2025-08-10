"""
Webhook router for alerts and notifications.
"""
from fastapi import APIRouter, Depends, Request, HTTPException
from app.services.alerts import AlertService
from app.models.alert import AlertPayload

# Create the webhook router
webhook_router = APIRouter(prefix="/webhook", tags=["Webhooks"])

@webhook_router.post("/alerts")
async def webhook_alerts(
    alert: AlertPayload,
    request: Request,
    alert_service: AlertService = Depends()
):
    """
    Endpoint for sending security alerts to external systems.
    """
    # Validate the webhook source (optional security check)
    if "X-Webhook-Secret" not in request.headers:
        raise HTTPException(status_code=401, detail="Missing webhook authentication")
    
    # Process and forward the alert
    result = await alert_service.process_alert(alert)
    
    return {"status": "success", "alert_id": result.alert_id}
