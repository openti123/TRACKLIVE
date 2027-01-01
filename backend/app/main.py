from fastapi import FastAPI
from .routers.deliveries import router as delivery_router
from fastapi import Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from .database import get_db

app = FastAPI(
    title="TrackLive API",
    description="Real-time delivery tracking platform",
    version="1.0.0"
)

# Register the delivery router
app.include_router(delivery_router)

@app.get("/")
def home():
    return {
        "application": "TrackLive",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/health/database")
def database_health(
    db: Session = Depends(get_db)
):

    try:

        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
