from fastapi import FastAPI

from app.database import Base, engine
from app.routes import router

app = FastAPI(
    title="RegSense API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Welcome to RegSense API"
    }