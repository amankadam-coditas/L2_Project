from pydantic import BaseModel, Field
from src.job_portal.schemas.enums import JobPostStatus

class ReviewJobPost(BaseModel):
    status: JobPostStatus
    job_post_id: str