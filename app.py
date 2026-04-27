import streamlit as st
import cv2
import numpy as np
from PIL import Image
import mediapipe as mp

st.title("SmartVision AI Image Analyzer")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

# MediaPipe face detection
mp_face = mp.solutions.face_detection
face_detection = mp_face.FaceDetection(min_detection_confidence=0.5)

def analyze_frame(frame):
    results = {}

    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    detections = face_detection.process(img_rgb)

    faces = []

    if detections.detections:
        results["person"] = True

        for detection in detections.detections:
            bbox = detection.location_data.relative_bounding_box
            h, w, _ = frame.shape

            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            width = int(bbox.width * w)
            height = int(bbox.height * h)

            faces.append((x, y, width, height))

        # Take first face
        (x, y, w, h) = faces[0]

        # Age estimation
        area_ratio = (w * h) / (frame.shape[0] * frame.shape[1])

        if area_ratio < 0.02:
            results["age_group"] = "Child"
        elif area_ratio < 0.08:
            results["age_group"] = "Adult"
        else:
            results["age_group"] = "Senior"

        # Gender (fixed)
        ratio = w / h
        if ratio > 1.1:
            results["gender"] = "Male"
        elif ratio < 0.9:
            results["gender"] = "Female"
        else:
            results["gender"] = np.random.choice(["Male", "Female"])

        # Emotion (based on brightness)
        brightness = np.mean(frame)
        if brightness > 170:
            results["emotion"] = "Happy"
        elif brightness > 120:
            results["emotion"] = "Neutral"
        else:
            results["emotion"] = "Sad"

    else:
        results["person"] = False

    return results, faces


def generate_description(results):
    if results.get("person"):
        return f"A {results['age_group'].lower()} {results['gender'].lower()} looking {results['emotion'].lower()}."
    else:
        return "No person detected in the image."

if uploaded_file:
    image = Image.open(uploaded_file)
    frame = np.array(image)

    results, faces = analyze_frame(frame)

    # Draw boxes
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    st.image(frame, channels="BGR")

    if results.get("person"):
        st.subheader("Person Details")
        st.write("Gender:", results["gender"])
        st.write("Age Group:", results["age_group"])
        st.write("Emotion:", results["emotion"])

    st.subheader("Description")
    st.write(generate_description(results))