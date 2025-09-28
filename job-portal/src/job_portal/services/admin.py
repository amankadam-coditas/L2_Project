from src.job_portal.schemas import employer as employer_schema
from src.job_portal.schemas import admin as admin_schema
from sqlalchemy.orm import Session
from src.job_portal.models.model import JobPost
import uuid
from fastapi import HTTPException
from src.job_portal.models.model import User as user_model
from src.job_portal.schemas.enums import DefaultJobPostStatus

# Admin can view the job posts received for Approval / rejected
def view_job_posts(status:DefaultJobPostStatus, db:Session):
    all_job_posts = db.query(JobPost).filter(JobPost.status == status.value).all()
    if len(all_job_posts)<=0:
        raise HTTPException(404, detail=f"No job post found for following status : {status.value}")
    return all_job_posts

# Admin can accept or reject job post applications.
def review_job_posts(job_post_review : admin_schema.ReviewJobPost, db:Session):
    try:
        job_post_id = uuid.UUID(job_post_review.job_post_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format.")
    job_post = db.query(JobPost).filter(JobPost.id == job_post_id).first()
    if job_post is None:
        raise HTTPException(401, detail="Unauthorized to perform action.")
    job_post.status = job_post_review.status.value
    db.commit()
    db.refresh(job_post)
    return job_post