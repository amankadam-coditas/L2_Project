from enum import Enum

class UserRoles(Enum):
    ADMIN = "admin"
    EMPLOYER = "employer"
    JOB_SEEKER = "job_seeker"

class DefaultJobPostStatus(Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"

class JobPostStatus(Enum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"
