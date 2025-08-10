# Health API Shield

A secure API gateway for healthcare data based on the Health API Shield architecture.

## Project Structure

```
app/
├── core/               # Core application settings
│   ├── config.py       # Configuration settings
│   └── __init__.py
├── db/                 # Database models and connection
│   ├── database.py     # Database connection utilities
│   ├── models.py       # SQLAlchemy models
│   └── __init__.py
├── middleware/         # FastAPI middleware components
│   ├── analytics_logger.py  # Request logging middleware
│   ├── auth.py         # Authentication middleware
│   ├── payload_inspector.py # Payload security scanning
│   ├── pii_shredder.py # PII removal middleware
│   ├── rate_limiter.py # Rate limiting middleware
│   ├── validator.py    # IP validation middleware
│   └── __init__.py
├── models/             # Pydantic models
│   ├── alert.py        # Alert models
│   ├── auth.py         # Authentication models
│   ├── inspection.py   # Payload inspection models
│   ├── rate_limit.py   # Rate limiting models
│   ├── validation.py   # Validation models
│   └── __init__.py
├── routers/            # API routes
│   ├── api.py          # Main API gateway routes
│   ├── health.py       # Health check endpoint
│   ├── webhook.py      # Webhook endpoints
│   └── __init__.py
├── services/           # Business logic services
│   ├── alerts.py       # Alert processing service
│   ├── analytics.py    # Analytics logging service
│   ├── auth.py         # Authentication service
│   ├── client_handler.py # Backend request handling
│   ├── payload_inspector.py # Payload inspection service
│   ├── pii_shredder.py # PII removal service
│   ├── rate_limiter.py # Rate limiting service
│   ├── validator.py    # IP validation service
│   └── __init__.py
└── __init__.py

main.py                 # Application entry point
init_db.py              # Database initialization script
requirements.txt        # Project dependencies
.env.example            # Example environment variables
```

## Database

The application uses SQLite for data storage. The database file will be created automatically at `./healthshield.db` when the application starts. To manually initialize the database, you can run:

```bash
python init_db.py
```

## Installation

## Setup

1. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file based on `.env.example`

4. Run the application:

```bash
uvicorn main:app --reload
```

## API Endpoints

- `POST /medx/{path}` - Main API gateway endpoint
- `GET /health` - Health check endpoint
- `POST /webhook/alerts` - Endpoint for security alerts

## Features

- IP Validation and Geo-fencing
- OAuth2/OpenID Authentication
- Payload Security Inspection
- Rate Limiting
- PII Sanitization
- Analytics Logging
- Security Event Monitoring
