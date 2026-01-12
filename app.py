from fastapi import FastAPI
from services import SERVICES
import requests
import time

app = FastAPI()

@app.get("/health")
def health_check():
    results = []

    for service in SERVICES:
        try:
            response = requests.get(service["url"])
            if response.status_code == 200:
                results.append({
                    "name": service["name"],
                    "status": "healthy",
                    "response_time": response.elapsed.total_seconds() * 1000,
                })
            else:
                results.append({
                    "name": service["name"],
                    "status": "unhealthy",
                    "response_time": response.elapsed.total_seconds() * 1000,
                })
        except requests.exceptions.RequestException as e:
            results.append({
                "name": service["name"],
                "status": "unhealthy",
                "response_time": "N/A",
                "error": str(e),
            })

    if any(result["status"] == "unhealthy" for result in results):
        return {"status": "unhealthy", "results": results}
    else:
        return {"status": "healthy", "results": results}