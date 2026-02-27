from fastapi import FastAPI
from app.database import db

app = FastAPI(title="Medication Reconciliation Service")

@app.get("/")
async def root():
    return {"message": "Service Running"}