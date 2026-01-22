import streamlit as st
from PIL import Image

st.title("Color to Grayscale Converter")

uploaded_image = st.file_uploader("Upload Image")

with st.expander("Start the camera!"):
    # Start the camera
    camera_image = st.camera_input("Camera")

if camera_image:
    # Create a pillow image instance
    img = Image.open(camera_image)

    # Convert the pillow image to gray scale
    gray_img = img.convert("L")

    # Print the gray scale image
    st.image(gray_img)

if uploaded_image:
    # Create a pillow image instance
    img = Image.open(uploaded_image)

    # Convert the pillow image to gray scale
    gray_img = img.convert("L")

    # Print the gray scale image
    st.image(gray_img)