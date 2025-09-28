from sqlalchemy import Column, String, Float, Integer, ForeignKey, UUID
from sqlalchemy.orm import relationship
from src.job_portal.database.database import Base
import uuid

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False, index=True)
    user_role = Column(String, nullable=False) # admin, employer, job_seeker

    job_seeker_info = relationship("JobSeekerProfile", back_populates="user_data", uselist=False, cascade="all, delete-orphan")
    job_post = relationship("JobPost", back_populates="employer", cascade="all, delete-orphan", uselist=True)
    job_application = relationship("JobApplication", back_populates="applicant_info", cascade="all, delete-orphan")

class JobSeekerProfile(Base):
    __tablename__ = "job_seeker_profile"
    id = Column(ForeignKey("users.id"), primary_key=True)
    full_name = Column(String, nullable=True)
    experience = Column(String, nullable=True)
    education = Column(String, nullable=True)
    skills = Column(String, nullable=True)
    hobbies = Column(String, nullable=True)
    user_data = relationship("User", back_populates="job_seeker_info")

class JobPost(Base):
    __tablename__ = "job_posts"
    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    employer_id = Column(ForeignKey("users.id"))
    title = Column(String)
    description = Column(String)
    salary = Column(Float)
    employer = relationship("User", back_populates="job_post", uselist=False)
    status = Column(String, default="pending") # pending, approved / rejected

class JobApplication(Base):
    __tablename__ = "job_applications"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_post_id = Column(ForeignKey("job_posts.id"))
    job_applicant_id = Column(ForeignKey("users.id"))
    status = Column(String, default="applied") # applied, shortlisted / rejected
    applicant_info = relationship("User", back_populates="job_application")