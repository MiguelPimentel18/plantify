from imagekitio import ImageKit
from app.core.config import settings

ik = ImageKit(
  private_key=settings.imagekit_private_key
)

MAX_FILE_SIZE = 20 * 1024 * 1024  

async def upload_image(image_bytes: bytes, filename: str, folder: str) -> str:
  if not image_bytes:
    raise ValueError("Empty image data provided.")
  
  if len(image_bytes) > MAX_FILE_SIZE:
    raise ValueError("Image size exceeds the maximum limit of 20 MB.")
  
  try: 
    response = ik.files.upload(
      file=image_bytes,
      file_name=filename,
      folder=folder
    )
    
    return response.url
  except Exception as e:
    raise RuntimeError(f"Failed to upload image: {str(e)}")