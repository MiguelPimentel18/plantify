from fastapi import APIRouter
from app.core.database import db

router = APIRouter()

@router.get("/featured")
async def get_featured_diseases():
  diseases = await db.disease.find_many(
    where={"featured": True},
    include={"plant": True}
  )

  return [
    {
      "id": d.id,
      "name": d.name,
      "description": d.description,
      "image_url": d.imageUrl,
      "treatment": d.treatment,
      "severity": d.severity,
      "plant": {
          "id": d.plant.id,
          "name": d.plant.name,
          "description": d.plant.description
      }
    }
    for d in diseases
  ]