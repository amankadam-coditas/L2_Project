from fastapi import APIRouter, HTTPException, Depends
from src.job_portal.schemas import employer as employer_schema
from src.job_portal.services import employer as employer_service, user as user_service
from sqlalchemy.orm import Session
from src.job_portal.database.database import get_db

router = APIRouter(prefix="/employer")

@router.post("/add-job-post",  dependencies=[Depends(user_service.check_access_role(["employer"]))])
def add_job_post(job_post_details:employer_schema.CreateJobPost, db = Depends(get_db), payload = Depends(user_service.get_current_user)):
    try:
        employer_id = payload["sub"]
        return employer_service.add_job_post(employer_id, job_post_details, db)
    except Exception as e:
        raise HTTPException(400, detail=f"Error : {e}")

@router.get("/get-applicants/{job_id}", dependencies=[Depends(user_service.check_access_role(["employer"]))], response_model=list[employer_schema.JobApplicationOut])
def get_applicants(job_id:str, db = Depends(get_db), payload = Depends(user_service.get_current_user)):
    try:
        all_applicants_list = employer_service.get_job_post_applicants(db = db, job_post_id=job_id, employer_id= payload["sub"])
        if all_applicants_list is None:
            raise HTTPException(404, detail=f"No applicants for Job I'd {job_id}")
        return all_applicants_list
    except Exception as e:
        raise HTTPException(400, detail=f"Error : {e}")
