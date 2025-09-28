from src.job_portal.schemas import employer as employer_schema
from sqlalchemy.orm import Session, joinedload
from src.job_portal.models.model import JobPost
import uuid
from fastapi import HTTPException
from src.job_portal.models.model import User as user_model, JobApplication

def add_job_post(employer_id : str, job_post_details:employer_schema.CreateJobPost, db:Session):
    try:
        employer_uuid = uuid.UUID(employer_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format.")
    user = db.query(user_model).filter(user_model.id == employer_uuid).first()
    if user is None:
        raise HTTPException(status_code=400, detail="User unauthorized.")
    new_job_post = JobPost(title = job_post_details.title, 
    description = job_post_details.description, 
    salary = job_post_details.salary)
    user.job_post.append(new_job_post)
    db.commit()
    db.refresh(new_job_post)
    return new_job_post

def get_job_post_applicants(db:Session, job_post_id:str, employer_id:str):
    try:
        employer_uuid = uuid.UUID(employer_id)
        job_post_uuid = uuid.UUID(job_post_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format.")
    is_valid_employer = db.query(JobPost).filter(JobPost.id == job_post_uuid, JobPost.employer_id == employer_uuid).first()
    if not is_valid_employer:
        raise HTTPException(400, detail=f"Not valid employer to view applicants.")
    job_applications = db.query(JobApplication).filter(
        JobApplication.job_post_id == job_post_uuid
    ).options(joinedload(JobApplication.applicant_info).joinedload(user_model.job_seeker_info)
    ).all()
    
    return job_applications

    