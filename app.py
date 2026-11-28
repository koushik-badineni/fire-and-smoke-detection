
import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np

st.set_page_config(
    page_title="Fire and Smoke Detection",
    page_icon="🔥",
    layout="wide"
)

@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

st.title("🔥 Fire and Smoke Detection")
st.write("Upload an image to detect fire and smoke using YOLOv8.")

confidence = st.slider(
    "Confidence Threshold",
    min_value=0.05,
    max_value=0.95,
    value=0.25,
    step=0.05
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    with st.spinner("Detecting fire and smoke..."):
        results = model.predict(
            source=image,
            conf=confidence,
            device="cpu",
            verbose=False
        )

    result = results[0]
    annotated_image = result.plot()
    annotated_image = Image.fromarray(
        annotated_image[:, :, ::-1]
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image, use_container_width=True)

    with col2:
        st.subheader("Detection Result")
        st.image(annotated_image, use_container_width=True)

    st.subheader("Detection Summary")

    counts = {"Fire": 0, "Smoke": 0}

    for box in result.boxes:
        class_id = int(box.cls[0])
        class_name = model.names[class_id]
        counts[class_name] = counts.get(class_name, 0) + 1

    c1, c2 = st.columns(2)

    c1.metric("🔥 Fire Detected", counts["Fire"])
    c2.metric("💨 Smoke Detected", counts["Smoke"])

    if len(result.boxes) == 0:
        st.warning("No fire or smoke detected in this image.")
