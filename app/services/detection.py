from app.core.database import db

async def get_disease_by_class(class_label: str):
  return await db.disease.find_unique(
    where={"classLabel": class_label},
    include={"plant": True}
  )

async def save_detection(device_id: str, class_label: str, confidence: float, image_url: str):
  device = await db.device.upsert(
    where={"deviceId": device_id},
    data={
      "create": {"deviceId": device_id},
      "update": {}
    }
  )
  
  disease = await db.disease.find_unique(
    where={"classLabel": class_label}
  )
  
  if not disease:
    return None

  detection = await db.detection.create(
    data={
      "deviceId": device.id,
      "diseaseId": disease.id,
      "imageUrl": image_url,
      "confidence": confidence
    }
  )
  
  return detection