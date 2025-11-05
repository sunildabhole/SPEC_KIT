from fastapi import FastAPI
from backend.src.api import matcher

app = FastAPI()

app.include_router(matcher.router)