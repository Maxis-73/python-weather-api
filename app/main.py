from fastapi import FastAPI
from .api.endpoints import router

app = FastAPI(
    title="Pyhton-Redis Weather API",
    description="An API for search weather information in one place",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Python-Redis Weather API: A Project From Roadmap.sh"
    }