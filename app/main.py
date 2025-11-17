from fastapi import FastAPI

from app.api import incidents_router
from app.database import Base, engine

app = FastAPI(title="Incident Tracker")
app.include_router(incidents_router)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
async def healthcheck():
    return {"status": "ok"}
