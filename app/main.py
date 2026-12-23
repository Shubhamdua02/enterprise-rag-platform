from fastapi import FastAPI

from app.health import get_health_status

app = FastAPI(
    title="Enterprise ML Platform",
    description="A hands-on AWS MLOps Platform",
    version="0.1.0",
)


@app.get("/")
def root() -> dict:
    return {"message": "Welcome to ML Enterprise Platform"}


@app.get("/health")
def health() -> dict:
    return get_health_status()
