from fastapi import APIRouter, Depends, HTTPException
from src.job_portal.schemas.enums import DefaultJobPostStatus
from src.job_portal.services.user import check_access_role, get_current_user
from src.job_portal.database.database import get_db
from src.job_portal.services import admin as admin_service
from src.job_portal.schemas import admin as admin_schema

router = APIRouter(prefix="/admin")

@router.get("/get-job-posts/{status}", dependencies=[Depends(check_access_role("admin"))])
def get_job_posts(status : DefaultJobPostStatus, db = Depends(get_db)):
    try:
        all_job_posts = admin_service.view_job_posts(status=status, db = db)
        return all_job_posts
    except Exception as e:
         raise HTTPException(400, detail = f"Error : {e}")
    
@router.post("/review-job-posts", dependencies=[Depends(check_access_role("admin"))])
def review_job_posts(job_post_review : admin_schema.ReviewJobPost, db = Depends(get_db)):
    try:
        response = admin_service.review_job_posts(job_post_review, db = db)
        return response
    except Exception as e:
        raise HTTPException(500, detail=f"Error : {e}")
    
