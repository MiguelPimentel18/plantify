import numpy as np
import tensorflow as tf
from PIL import Image
import io

IMAGE_SIZE = (224, 224)

def preprocess_image(image_bytes: bytes) -> np.ndarray:
  image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
  image = image.resize(IMAGE_SIZE)
  img_array = tf.keras.utils.img_to_array(image)
  img_array = np.expand_dims(img_array, axis=0)
  return img_array