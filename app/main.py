from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.auth import router as auth_router


app = FastAPI(title="Senim Test API")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
