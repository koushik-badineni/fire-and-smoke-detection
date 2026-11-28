# 🔥 Fire and Smoke Detection using YOLOv8

An image-based Fire and Smoke Detection application built using **YOLOv8n, Python, and Streamlit**. The project detects fire and smoke in uploaded images and displays bounding boxes with confidence scores.

## 📌 Project Overview

Early identification of fire and smoke can help improve situational awareness. This project uses a YOLOv8 object detection model to identify two classes:

- 🔥 Fire
- 💨 Smoke

Users can upload an image through a Streamlit interface and view the model's predictions.

## 🎯 Project Objectives

- Detect fire and smoke in images.
- Identify object locations using bounding boxes.
- Display prediction confidence scores.
- Provide an interactive application using Streamlit.
- Evaluate model performance using standard object detection metrics.

## 🛠️ Technologies Used

- Python
- YOLOv8n (Ultralytics)
- PyTorch
- Roboflow
- Google Colab
- OpenCV
- Streamlit
- Pillow

## 📂 Dataset

The project uses the **ECO Group Fire & Smoke** dataset from Roboflow Universe.

Dataset: https://universe.roboflow.com/eco-group/fire-smoke-yvnrc

Dataset classes:
1. Fire
2. Smoke

Dataset split:
- Training: 7,001 images
- Validation: 2,001 images
- Testing: 998 images

Dataset license: CC BY 4.0. Refer to the original dataset page for attribution and license terms.

## 🧠 Model Training

The project uses YOLOv8n, a lightweight object detection model.

Training configuration:
- Model: YOLOv8n
- Epochs: 30
- Image size: 640 × 640
- Batch size: 16
- Training environment: Google Colab with NVIDIA Tesla T4 GPU

## 📊 Final Model Evaluation

The final model was evaluated on the independent test split.

| Metric | Overall Score |
|---|---:|
| Precision | 74.47% |
| Recall | 61.66% |
| mAP@50 | 68.89% |
| mAP@50–95 | 38.98% |

### Class-wise Performance

| Class | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---:|---:|---:|---:|
| Fire | 80.6% | 73.7% | 79.8% | 47.1% |
| Smoke | 68.3% | 49.7% | 57.9% | 30.9% |

**Observation:** The model performs better on Fire detection than Smoke detection. Smoke detection remains an area for improvement.

## 🚀 Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/koushik-badineni/fire-and-smoke-detection.git
cd fire-and-smoke-detection
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Streamlit

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🖥️ Application Features

- Image upload support (JPG and PNG).
- Adjustable confidence threshold.
- Fire and Smoke object detection.
- Bounding-box visualization.
- Confidence score display.
- Detection count summary.

## ⚠️ Limitations

- Smoke detection performance is lower than Fire detection performance.
- Some smoke images may be missed or incorrectly classified as Fire.
- Bounding boxes may sometimes include background regions.
- Performance can vary depending on lighting, image quality, and environmental conditions.

**Important:** This project is an educational prototype and is not a certified fire detection, emergency alert, or life-safety system. It should not replace approved fire safety equipment.

## 🔮 Future Improvements

- Improve Smoke detection and reduce class confusion.
- Expand and improve the training dataset.
- Experiment with model optimization.
- Explore real-time video detection.
- Deploy the application online.

## 👨‍💻 Author

**Badineni Manikanta Koushik**

B.Tech – Computer Science and Engineering (IoT)

GitHub: https://github.com/koushik-badineni

---

⭐ If you find this project interesting, consider giving the repository a star!
