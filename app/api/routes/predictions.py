from fastapi import APIRouter, File, UploadFile, HTTPException, Form
from app.services.detection import get_disease_by_class, save_detection
from app.services.classifier import predict
from app.services.imagekit import upload_image
from datetime import datetime
import uuid

router = APIRouter()

@router.post("/")
async def predict_disease(
  file: UploadFile = File(...),
  device_id: str = Form(default="anonymous")
): 
  if not file.content_type.startswith("image/"):
    raise HTTPException(status_code=400, detail= "Invalid file type.")
  
  image_bytes = await file.read()
  if len(image_bytes) == 0:
    raise HTTPException(status_code=400, detail= "Empty file.")
  
  try: 
    result = predict(image_bytes)
    
    now = datetime.now()
    folder = f"/detections/{device_id}"
    filename = f"{device_id}_{now.strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4()}.jpg"
    
    image_url = await upload_image(image_bytes, filename, folder)

    
    disease = await get_disease_by_class(result["class"])
    
    await save_detection(
      device_id=device_id,
      class_label=result["class"],
      confidence=result["confidence"],
      image_url=image_url
    )
    
    return {
      "prediction": result,
      "image_url": image_url,
      "disease": {
        "name": disease.name,
        "description": disease.description,
        "treatment": disease.treatment,
        "severity": disease.severity,
        "featured": disease.featured,
        "plant": {
          "name": disease.plant.name,
          "description": disease.plant.description,
        }
      } if disease else None
    }
  except Exception as e:
    raise HTTPException(status_code=500, detail= f"Prediction failed: {str(e)}")