from fastapi import APIRouter, HTTPException
from app.core.database import db

router = APIRouter()

@router.get("/{device_id}")
async def get_detections(device_id: str):
  device = await db.device.find_unique(
    where={"deviceId": device_id},
    include={
      "detections": {
        "include": {
          "disease": {
            "include": {
              "plant": True
            }
          }
        },
        "order_by": {"detectedAt": "desc"}
      }
    }
  )

  if not device:
    raise HTTPException(status_code=404, detail="Dispositivo no encontrado")

  return {
    "device_id": device_id,
    "detections": [
      {
        "id": d.id,
        "image_url": d.imageUrl,
        "confidence": d.confidence,
        "detected_at": d.detectedAt,
        "disease": {
          "id": d.disease.id,
          "name": d.disease.name,
          "description": d.disease.description,
          "treatment": d.disease.treatment,
          "severity": d.disease.severity,
          "plant": {
              "id": d.disease.plant.id,
              "name": d.disease.plant.name,
          }
        }
      }
      for d in device.detections
    ]
  }