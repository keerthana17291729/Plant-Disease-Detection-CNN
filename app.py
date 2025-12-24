# Streamlit app placeholder
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("model/plant_disease_model.h5")

st.title("Plant Disease Detection using CNN")

uploaded_file = st.file_uploader("Upload a leaf image", type=["jpg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file).resize((224,224))
    img_array = np.array(image) / 255.0
    img_array = img_array.reshape(1,224,224,3)

    prediction = model.predict(img_array)[0][0]

    if prediction > 0.5:
        st.success("Diseased Leaf")
    else:
        st.success("Healthy Leaf")
