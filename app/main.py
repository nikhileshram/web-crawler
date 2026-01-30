from fastapi import FastAPI
from app.config import settings
from app.routers import crawl

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A web crawler API for extracting content from URLs"
)

# Include routers
app.include_router(crawl.router)


@app.get("/health-check")
def read_root():
    """Health check endpoint."""
    return {
        "message": "Hello FastAPI",
        "app": settings.app_name,
        "version": settings.app_version
    }
