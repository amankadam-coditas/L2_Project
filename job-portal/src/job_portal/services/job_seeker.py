from src.job_portal.schemas import job_seeker as job_seeker_schema
from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.job_portal.models.model import User, JobSeekerProfile, JobPost, JobApplication
import uuid
from src.job_portal.schemas.enums import JobPostStatus

def update_profile(user_id : str, profile_info : job_seeker_schema.UpdateJobSeekerProfile, db : Session):
    try:
        user_uuid = uuid.UUID(user_id)
    except:
        raise HTTPException(400, detail="Invalid UUID Format.")
    user_info = db.query(User).filter(User.id == user_uuid).first()

    if user_info is None:
        raise HTTPException(400, detail="User Profile not found.")
    
    job_seeker_profile = user_info.job_seeker_info
    if job_seeker_profile is None:
        job_seeker_profile = JobSeekerProfile(id = user_uuid)
        db.add(job_seeker_profile)

    if profile_info.full_name:
        job_seeker_profile.full_name = profile_info.full_name
    if profile_info.education:
        job_seeker_profile.education = profile_info.education
    if profile_info.experience:
        job_seeker_profile.experience = profile_info.education
    if profile_info.hobbies:
        job_seeker_profile.hobbies = profile_info.hobbies
    if profile_info.skills:
        job_seeker_profile.skills = profile_info.skills
    
    db.commit()
    db.refresh(job_seeker_profile)
    return job_seeker_profile

def get_job_posts(db : Session):
    job_posts = db.query(JobPost).filter(JobPost.status==JobPostStatus.ACCEPTED.value).all()
    if job_posts is None:
        raise HTTPException(404, detail="No active job posts found.")
    return job_posts

def apply_for_job(applicant_id : str, job_id : str, db : Session):
    try:
        applicant_uuid = uuid.UUID(applicant_id)
        job_uuid = uuid.UUID(job_id)
    except:
        raise HTTPException(400, detail="Invalid UUID Format.")
    already_applied = db.query(JobApplication).filter(JobApplication.job_post_id == job_uuid, JobApplication.job_applicant_id == applicant_uuid).first()
    if already_applied:
        raise HTTPException(400, detail=f"Already applied for the Job I'd {job_uuid}")
    applicant_profile = db.query(User).filter(User.id == applicant_uuid).first()
    if applicant_profile is None:
        raise HTTPException(404, detail="Profile not found.")
    job_application = JobApplication(job_applicant_id = applicant_profile.id, job_post_id = job_uuid)
    db.add(job_application)
    db.commit()
    db.refresh(job_application)
    return job_application
