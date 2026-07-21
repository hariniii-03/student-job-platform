"""
FastAPI application entrypoint.
Run with:  uvicorn app.main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api import auth

app = FastAPI(
    title="AI-Powered Student Job & Internship Matching Platform",
    description="Backend API for student/company/admin roles, job matching, and applications.",
    version="0.1.0",
)

# Allow the React frontend (running on a different port/origin) to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Health"])
def read_root():
    """Basic health check — confirms the API is running."""
    return {"status": "ok", "message": "Student Job Matching Platform API is running"}


@app.get("/health", tags=["Health"])
def health_check():
    """Used by hosting platforms (e.g. Render) to verify the service is alive."""
    return {"status": "healthy", "environment": settings.ENVIRONMENT}


app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])

# Routers for students, companies, jobs, applications, etc. will be
# included here in later modules, e.g.:
# from app.api import students
# app.include_router(students.router, prefix="/api/students", tags=["Students"])