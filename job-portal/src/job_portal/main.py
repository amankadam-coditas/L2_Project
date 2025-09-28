from fastapi import FastAPI
from src.job_portal.routers.api_router import api_router

app = FastAPI(title="Job Portal - L2 Project")
app.include_router(api_router)

@app.get("/")
def health_status():
    health = {"msg":"OK", "status":"Good"}
    return health