from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from src.job_portal.core.config import setting

DATABASE_URL = setting.DATABASE_URL

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
