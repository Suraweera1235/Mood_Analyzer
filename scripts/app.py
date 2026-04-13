import streamlit as st
import cv2
from ultralytics import YOLO
from collections import Counter

st.title("🛒 Smart Retail Analytics Dashboard")

# Load model
model = YOLO('D:/yolo_runs/retail_scratch/weights/best.pt')

run = st.checkbox("Start Camera")

FRAME_WINDOW = st.image([])

cap = cv2.VideoCapture(0)

while run:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    # Count detected objects
    labels = []
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            labels.append(model.names[cls])

    counts = Counter(labels)

    # Show frame
    annotated_frame = results[0].plot()
    FRAME_WINDOW.image(annotated_frame, channels="BGR")

    # Show analytics
    st.subheader("📊 Product Counts")
    st.write(counts)

cap.release()