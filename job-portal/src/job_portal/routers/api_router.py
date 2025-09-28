from fastapi import APIRouter
from src.job_portal.routers.auth_router import router as auth_routes
from src.job_portal.routers.employer_router import router as employer_routes
from src.job_portal.routers.admin_router import router as admin_routes
from src.job_portal.routers.job_seeker_router import router as job_seeker_routes

api_router = APIRouter()

api_router.include_router(auth_routes, tags=["auth"])
api_router.include_router(employer_routes, tags=["employer"])
api_router.include_router(admin_routes, tags=["admin"])
api_router.include_router(job_seeker_routes, tags=["job-seeker"])