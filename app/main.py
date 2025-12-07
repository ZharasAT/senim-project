from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.auth import router as auth_router
from app.reports import router as reports_router


app = FastAPI(title="Senim Test API")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(reports_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
