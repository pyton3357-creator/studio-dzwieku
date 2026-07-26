"""Studio Dźwięku - Audio Studio Backend

A professional Digital Audio Workstation API built with FastAPI.
"""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn

# Import routers
from app.api import audio_routes, project_routes, effects_routes

# Create uploads directory if it doesn't exist
if not os.path.exists('uploads'):
    os.makedirs('uploads')


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle manager"""
    # Startup
    print("🎵 Studio Dźwięku starting up...")
    yield
    # Shutdown
    print("🎵 Studio Dźwięku shutting down...")


# Create FastAPI app
app = FastAPI(
    title="Studio Dźwięku API",
    description="Professional Digital Audio Workstation API",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(audio_routes.router, prefix="/api/audio", tags=["Audio"])
app.include_router(project_routes.router, prefix="/api/projects", tags=["Projects"])
app.include_router(effects_routes.router, prefix="/api/effects", tags=["Effects"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Studio Dźwięku API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Studio Dźwięku"}


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)}
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )