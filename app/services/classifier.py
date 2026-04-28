import json
import numpy as np
import tensorflow as tf
from utils.image import preprocess_image
from app.core.config import settings

model = tf.keras.models.load_model(settings.model_path)

with open(settings.class_names_path) as f:
  class_names = json.load(f)

def predict(image_bytes: bytes) -> dict:
  img_array = preprocess_image(image_bytes)
  predictions = model.predict(img_array, verbose=0)
  predicted_index = int(np.argmax(predictions[0]))
  confidence = float(predictions[0][predicted_index])

  return {
    "class": class_names[predicted_index],
    "confidence": confidence,
    "index": predicted_index
  }