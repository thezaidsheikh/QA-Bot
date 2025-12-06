# app/main.py
from fastapi import FastAPI
from .api import router as api_router
from app.db.database import initialize_database

def create_app() -> FastAPI:
    app = FastAPI()
    initialize_database()
    @app.get("/")
    def check_health():
        return {"message": "Server is up and running."}
    
    app.include_router(api_router, prefix="/api")
    return app

app = create_app()
