import streamlit as st
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from PIL import Image
from sklearn.preprocessing import LabelEncoder

st.set_page_config(page_title="M.FaceShapeFinder", page_icon="💁‍♀️")

# Load model and label classes
model = load_model("face_shape_model.h5")
le = LabelEncoder()
le.classes_ = np.load("classes.npy")

# Preprocessing function
def predict_face_shape(image):
    image = cv2.resize(image, (100, 100))  # Resize same as training
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    predictions = model.predict(image)
    class_index = np.argmax(predictions)
    face_shape = le.inverse_transform([class_index])[0]
    return face_shape

# Streamlit UI
st.title("💁‍♀️ M.FaceShapeFinder")
st.markdown("Upload a photo or use your camera to find out your face shape!")

# Option 1: Upload from file
uploaded_file = st.file_uploader("Choose an image from your device:", type=["jpg", "jpeg", "png"])

# Option 2: Take a photo from webcam
captured_image = st.camera_input("...or take a photo with your camera")

# Determine source image
if uploaded_file or captured_image:
    # Use uploaded file first if both are given
    image_file = uploaded_file if uploaded_file else captured_image
    image = Image.open(image_file)
    st.image(image, caption="Input Image", use_column_width=True)

    img_array = np.array(image)

    if st.button("Predict Face Shape"):
        try:
            result = predict_face_shape(img_array)
            st.success(f"Your Face Shape is: **{result}** 💖")
        except:
            st.error("Oops! Couldn't process the image. Try another one.")

# Footer - Styled with HTML/CSS for 3-column layout
st.markdown("---")
footer_html = """
<style>
.footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 0;
    font-family: 'Inter', sans-serif;
    color: #666;
    border-top: 1px solid #eee;
    margin-top: 50px;
}
.footer-left {
    flex: 1;
    text-align: left;
    font-weight: bold;
    font-size: 1.1em;
    color: #333;
}
.footer-center {
    flex: 2;
    text-align: center;
    font-size: 0.9em;
}
.footer-right {
    flex: 1;
    text-align: right;
}
.social-links a {
    margin-left: 15px;
    text-decoration: none;
    color: #007bff;
    font-weight: 500;
}
.social-links a:hover {
    color: #0056b3;
}
@media (max-width: 768px) {
    .footer {
        flex-direction: column;
        text-align: center;
    }
    .footer-left, .footer-center, .footer-right {
        margin-bottom: 10px;
        text-align: center;
    }
}
</style>
<div class="footer">
    <div class="footer-left">
        M.FaceShapeFinder
    </div>
    <div class="footer-center">
        © 2026 M.FaceShapeFinder • Designed & Developed by Mann Prajapati
    </div>
    <div class="footer-right social-links">
        <a href="https://www.instagram.com/mannprajapati.ai/" target="_blank">Instagram</a>
        <a href="https://www.linkedin.com/in/prajapatimann2502" target="_blank">LinkedIn</a>
        <a href="https://github.com/MannPrajapati-Git" target="_blank">GitHub</a>
    </div>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
