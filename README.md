# Health Check Service

A FastAPI-based health check service that monitors the availability and status of multiple services. The service performs HTTP health checks on configured services and returns a comprehensive status report.

## Features

- Monitor multiple services simultaneously
- Returns overall system health status
- Individual service status with response times
- Error handling for connection failures, timeouts, and DNS errors
- Response time tracking (in milliseconds)
- RESTful API endpoint

## Installation

1. Install Python 3.7 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Configure the services to monitor by editing `services.py`. Add or modify service entries in the `SERVICES` list:

```python
SERVICES = [
    {
        "name": "Service 1",
        "url": "http://service1.com",
        "description": "Service 1 is a service that provides a REST API",
    },
    # Add more services here
]
```

Each service entry should include:
- `name`: A descriptive name for the service
- `url`: The HTTP/HTTPS endpoint to check
- `description`: Optional description of the service

## Usage

### Running the Service

Start the FastAPI server using uvicorn:

```bash
uvicorn app:app --reload
```

Or using Python module syntax:

```bash
python -m uvicorn app:app --reload
```

The service will be available at `http://localhost:8000` by default.

### API Endpoint

#### GET `/health`

Performs health checks on all configured services and returns the status.

**Response Format:**

```json
{
  "status": "healthy" | "unhealthy",
  "results": [
    {
      "name": "Service 1",
      "status": "healthy" | "unhealthy",
      "response_time": 123.45
    },
    {
      "name": "Service 2",
      "status": "unhealthy",
      "response_time": "N/A",
      "error": "Connection refused"
    }
  ]
}
```

**Response Fields:**
- `status`: Overall system status. "unhealthy" if any service is unhealthy, otherwise "healthy"
- `results`: Array of individual service check results
  - `name`: Service name
  - `status`: "healthy" (HTTP 200) or "unhealthy" (non-200 or exception)
  - `response_time`: Response time in milliseconds, or "N/A" for connection failures
  - `error`: Error message (only present when a RequestException occurs)

**Example Response (All Healthy):**

```json
{
  "status": "healthy",
  "results": [
    {
      "name": "Service 1",
      "status": "healthy",
      "response_time": 45.23
    },
    {
      "name": "Service 2",
      "status": "healthy",
      "response_time": 32.15
    }
  ]
}
```

**Example Response (One Unhealthy):**

```json
{
  "status": "unhealthy",
  "results": [
    {
      "name": "Service 1",
      "status": "healthy",
      "response_time": 45.23
    },
    {
      "name": "Service 2",
      "status": "unhealthy",
      "response_time": "N/A",
      "error": "HTTPSConnectionPool(host='service2.com', port=443): Max retries exceeded"
    }
  ]
}
```

## Health Check Logic

- A service is considered **healthy** if it returns an HTTP 200 status code
- A service is considered **unhealthy** if:
  - It returns a non-200 HTTP status code (e.g., 404, 500)
  - A `RequestException` occurs (connection errors, timeouts, DNS failures)

The overall system status is "unhealthy" if any individual service is unhealthy.

## Project Structure

```
health_check_service/
├── app.py              # FastAPI application and health check endpoint
├── services.py         # Service configuration
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── analysis.md        # Detailed analysis of the service
```

## Dependencies

- `fastapi`: Web framework for building the API
- `uvicorn`: ASGI server for running FastAPI
- `requests`: HTTP library for making service health checks
