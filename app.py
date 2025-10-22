import streamlit as st
from PIL import Image
import os

# Path to Flickr8k images folder
IMAGE_FOLDER = "data/Flickr8k_images"

# Mock model loading and inference (replace with your real model)
def generate_caption(image_path):
    # TODO: Replace with actual model prediction logic
    return "A group of children playing in the park."

st.title("Flickr8K Image Captioning using CNNs+LSTMs")
st.write("""
Upload an image from the Flickr8k dataset (or your own), and get a caption generated using a trained CNN+LSTM model!
""")

uploaded_file = st.file_uploader("Choose a Flickr8k image...", type=["jpg", "jpeg", "png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.write("Generating caption...")

    temp_image_path = "temp_uploaded_image.jpg"
    image.save(temp_image_path)

    caption = generate_caption(temp_image_path)
    st.success(f"Caption: {caption}")

    os.remove(temp_image_path)

st.write("**Dataset used:**")
st.markdown("""
- [Flickr8k Dataset on Kaggle](https://www.kaggle.com/datasets/adityajn105/flickr8k)
- [Flickr8k Official Dataset](https://github.com/jbrownlee/Datasets)
""")