from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.database import db
from app.api.routes import predictions, health, detections, diseases

@asynccontextmanager
async def lifespan(app: FastAPI):
  await db.connect()
  yield
  await db.disconnect()

app = FastAPI(
  title="Plant Disease Detection API",
  description="Detect plant diseases from images using a pre-trained model.",
  version="1.0.0",
  lifespan=lifespan
)

@app.get("/")
def root():
  return {
    "status": "ok",
    "message": "Plant Disease Detection API is running."
  }

app.include_router(health.router, prefix="/health")
app.include_router(predictions.router, prefix="/predict")
app.include_router(detections.router, prefix="/detections")
app.include_router(diseases.router, prefix="/diseases")