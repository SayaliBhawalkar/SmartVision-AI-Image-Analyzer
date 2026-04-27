SmartVision AI Image Analyzer

AI Image Analyzer is a simple web-based application built using Streamlit, OpenCV, and MediaPipe that 

allows users to upload images and automatically analyze them using computer vision techniques. 

The system detects human presence and provides additional insights such as gender, age group, and emotion, 

along with a simple natural language description of the image.

🚀 Features

📤 Upload image (JPG, PNG, JPEG)

👤 Detect presence of a person in the image

🧑 Gender prediction (Male / Female / Unknown)

🎂 Age group classification (Child / Adult / Senior)

😊 Emotion detection (Happy / Sad / Neutral)

🖼️ Face detection using MediaPipe

📝 Auto-generated simple image description

📦 Bounding box visualization on detected faces

🛠️ Tech Stack

Python 🐍

Streamlit (Web App UI)

OpenCV (Image Processing)

MediaPipe (Face Detection)

NumPy (Data Processing)

PIL (Image Handling)


🧠 How It Works


User uploads an image through Streamlit interface

MediaPipe detects faces in the image

OpenCV processes image for analysis

System estimates:

Age group (based on face size ratio)

Gender (based on heuristic logic)

Emotion (based on brightness levels)

A short natural language description is generated

Output is displayed with detected face bounding boxes

📸 Output Example

“A young female looking happy.”

🔮 Future Improvements
Integrate deep learning models (YOLO / CNN / DeepFace)
Add real-time webcam detection
Improve emotion detection accuracy
Extend support for video analysis
Deploy on Streamlit Cloud / Hugging Face Spaces
