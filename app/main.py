from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Candidate Intelligence API")

app.include_router(router)