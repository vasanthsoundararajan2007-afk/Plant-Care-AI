
import numpy as np
import streamlit as st
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "models" / "plantcare_model.keras"


# Load TensorFlow only when the model is first needed
@st.cache_resource
def load_model():
    import tensorflow as tf

    model = tf.keras.models.load_model(MODEL_PATH)
    return model


class_names = [
    "Pepper__bell___Bacterial_spot",
    "Pepper__bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato_Bacterial_spot",
    "Tomato_Early_blight",
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites_Two_spotted_spider_mite",
    "Tomato__Target_Spot",
    "Tomato__Tomato_YellowLeaf__Curl_Virus",
    "Tomato__Tomato_mosaic_virus",
    "Tomato_healthy"
]


def predict_plant(image):

    model = load_model()

    image = image.convert("RGB")
    image = image.resize((128, 128))

    image_array = np.asarray(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model(image_array, training=False).numpy()

    top_indices = np.argsort(predictions[0])[-5:][::-1]

    for index in top_indices:
        print(
            class_names[index],
            round(float(predictions[0][index]) * 100, 2),
            "%"
        )

    predicted_index = int(np.argmax(predictions[0]))

    confidence = float(predictions[0][predicted_index]) * 100

    predicted_class = class_names[predicted_index]

    return predicted_class, confidence
