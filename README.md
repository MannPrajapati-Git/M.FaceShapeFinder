# M.FaceShapeFinder

A premium AI-powered Face Shape Detector designed to identify face shapes from photos or real-time camera input using Deep Learning and Streamlit.

## Description

- **Face Shape Recognition**: Identifies various face shapes (Heart, Oval, Round, Square, etc.) using a trained CNN model.
- **Dual Input Modes**: Seamlessly upload images from your device or use your webcam for real-time capture.
- **Deep Learning Brain**: Powered by a TensorFlow/Keras model (`face_shape_model.h5`) for high-accuracy predictions.
- **Modern UI**: A clean and interactive dashboard built with Streamlit, optimized for a premium user experience.
- **Preprocessing**: Robust image preprocessing using OpenCV to ensure consistent results across different lighting and resolutions.

## Tech Stack

- **Frontend**: Streamlit, PIL (Image processing).
- **Backend/AI**: TensorFlow, Keras, NumPy, OpenCV, Scikit-learn (Label Encoding).
- **Model**: Custom Convolutional Neural Network (CNN).
- **Environment**: Python-based data science stack.

## How to Run

### 1. Environment Setup

1. Ensure you have **Python 3.8+** installed.
2. Clone or navigate to the project root directory.
3. It is recommended to create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install all required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 2. Run the Application

1. The frontend code is located in the `FaceShape_detector_frontend` folder.
2. Start the Streamlit server from the project root:
   ```bash
   streamlit run FaceShape_detector_frontend/app.py
   ```
3. Open the provided local URL in your browser to start using **M.FaceShapeFinder**.

---

## Developed By

### **Mann Prajapati**

_MERN Stack Developer & UI/UX enthusiast_

**M.FaceShapeFinder** is designed and developed by **Mann Prajapati**, a developer focused on building intelligent, modern, and interactive web applications. This project showcases the integration of computer vision with accessible web interfaces.

#### **Connect with Me:**

- **Instagram**: [mannprajapati.ai](https://www.instagram.com/mannprajapati.ai/)
- **LinkedIn**: [prajapatimann2502](https://www.linkedin.com/in/prajapatimann2502)
- **GitHub**: [MannPrajapati-Git](https://github.com/MannPrajapati-Git)

---

© 2026 M.FaceShapeFinder • Designed & Developed by Mann Prajapati
