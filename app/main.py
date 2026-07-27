from fastapi import FastAPI

from app.database import Base, engine

from app.routes.auth import router as auth_router
from app.routes.documents import router as document_router

app = FastAPI(
    title="RegSense API",
    version="1.0.0"
)
Base.metadata.create_all(bind=engine)
app.include_router(auth_router)
app.include_router(document_router)





@app.get("/")
def root():
    return {
        "message": "Welcome to RegSense API"
    }