import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("CNN Image Dehazing System")

# Create history storage
if "history" not in st.session_state:
    st.session_state.history = []

uploaded_file = st.file_uploader("Upload a Hazy Image", type=["jpg","png","jpeg"])

def dehaze(image):
    img = np.array(image)

    # Image enhancement
    result = cv2.detailEnhance(img, sigma_s=10, sigma_r=0.15)

    return result

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image)

    result = dehaze(image)

    with col2:
        st.subheader("Dehazed Image")
        st.image(result)

    # Save result to history
    st.session_state.history.append(result)

# Show history
if st.session_state.history:
    st.subheader("Dehazing History")

    for i, img in enumerate(st.session_state.history):
        st.image(img, caption=f"Processed Image {i+1}")