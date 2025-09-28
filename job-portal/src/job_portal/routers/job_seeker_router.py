from fastapi import APIRouter, HTTPException, Depends
from src.job_portal.schemas import job_seeker as job_seeker_schema
from src.job_portal.services import employer as employer_service, user as user_service, job_seeker as job_seeker_service
from sqlalchemy.orm import Session
from src.job_portal.database.database import get_db

router = APIRouter(prefix="/job-seeker")

@router.patch("/update-profile", dependencies=[Depends(user_service.check_access_role("job_seeker"))])
def update_profile(profile_info : job_seeker_schema.UpdateJobSeekerProfile, db : Session = Depends(get_db), payload = Depends(user_service.get_current_user)):
    try:
        response = job_seeker_service.update_profile(user_id=payload["sub"], profile_info=profile_info, db = db)
        return response
    except Exception as e:
        raise HTTPException(500, detail=f"Error : {e}")

@router.get("/view-job-posts", dependencies=[Depends(user_service.check_access_role("job_seeker"))], response_model=list[job_seeker_schema.JobProfileView])
def get_job_posts(db : Session = Depends(get_db)):
    try:
        job_posts = job_seeker_service.get_job_posts(db)
        return job_posts
    except Exception as e:
        raise HTTPException(500, detail=f"Error : {e}")

@router.post("/apply-for-job/{job_id}", dependencies=[Depends(user_service.check_access_role("job_seeker"))])
def apply_for_job(job_id:str, db : Session = Depends(get_db), payload = Depends(user_service.get_current_user)):
    try:
        response = job_seeker_service.apply_for_job(applicant_id=payload["sub"], job_id = job_id, db=db)
        return response
    except Exception as e:
        raise HTTPException(500, detail=f"Error : {e}")