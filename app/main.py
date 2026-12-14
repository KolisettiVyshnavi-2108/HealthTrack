
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.database import Base, engine
from app import models
from app.routes import router


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


# Create database tables if they do not already exist
Base.metadata.create_all(bind=engine)


# Initialize FastAPI application
app = FastAPI(
    title="HealthTrack API",
    description="Patient Symptom Tracking Application",
    version="1.0.0"
)


# Register API routes
app.include_router(router)


@app.get("/health")
def health_check():
    """Check whether the API is running."""

    return {
        "status": "healthy",
        "message": "HealthTrack API is running"
    }


@app.get("/", include_in_schema=False)
def serve_frontend():
    """Serve the HealthTrack dashboard."""

    return FileResponse(FRONTEND_DIR / "index.html")
