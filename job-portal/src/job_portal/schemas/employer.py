from pydantic import BaseModel, Field
from uuid import UUID
from typing import List, Optional


class CreateJobPost(BaseModel):
    title : str = Field(...)
    description : str = Field(...)
    salary : float = Field(..., gt=0)

class PostedJobStatus(CreateJobPost):
    status: str

class JobSeekerProfileOut(BaseModel):
    full_name: Optional[str]
    experience: Optional[str]
    education: Optional[str]

class ApplicantInfo(BaseModel):
    id: UUID
    email: str
    user_role: str
    job_seeker_info: Optional[JobSeekerProfileOut]

class JobApplicationOut(BaseModel):
    id: UUID
    job_post_id: UUID
    job_applicant_id: UUID
    status: str
    applicant_info: ApplicantInfo

    class Config:
        from_attributes = True
