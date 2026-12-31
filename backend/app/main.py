from fastapi import FastAPI
from .routers.deliveries import router as delivery_router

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

