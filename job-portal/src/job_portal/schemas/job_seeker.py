from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID

class UpdateJobSeekerProfile(BaseModel):
    full_name : Optional[str] = None
    experience : Optional[str] = None
    education : Optional[str] = None
    skills : Optional[str] = None 
    hobbies : Optional[str] = None

    class Config:
        from_attributes = True

class JobProfileView(BaseModel):
    id : UUID
    description : str
    title : str 
    salary : float 