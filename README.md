# 👁️ EyeVision AI Camera

An intelligent real-time AI Camera project built with Python and OpenCV that detects human faces using Haar Cascade Classifier technology.

Developed by **MD. Atiqul Islam (Atik)**.

---

## 📌 Features

- 🎥 Real-time webcam access
- 😀 Face detection using AI
- 🟩 Face bounding box visualization
- ⚡ Live FPS counter
- 🖥️ Modern camera interface
- ⌨️ Press `Q` to exit application
- 🧠 Lightweight and fast performance

---

## 🛠️ Technologies Used

- Python 3
- OpenCV (`cv2`)
- Haar Cascade Face Detection
- NumPy

---

## 📂 Project Structure

```bash
EyeVision-AI-Camera/
│
├── eyevision_ai_camera.py
├── README.md
└── requirements.txt
```

---

## 🚀 Installation

### 1️⃣ Clone Repository

```bash
git clone (https://github.com/ATIQULTIU/-EyeVision-AI-Camera-1)git
```

### 2️⃣ Enter Project Folder

```bash
cd EyeVision-AI-Camera
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install opencv-python
```

---

## ▶️ Run the Project

```bash
python eyevision_ai_camera.py
```

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| Q | Exit Application |

---

## 🧠 How It Works

The application uses:

- OpenCV VideoCapture to access webcam
- Haar Cascade Classifier for face detection
- Real-time frame processing
- OpenCV drawing functions for UI display

Detected faces are highlighted with green rectangles and labeled automatically.

---

## 📸 Demo Features

- Real-time face tracking
- FPS monitoring
- Developer information overlay
- AI-powered camera interface

---

## 📦 Requirements

Create a `requirements.txt` file:

```txt
opencv-python
numpy
```

---

## 🔧 Troubleshooting

### ❌ No module named 'cv2'

Install OpenCV:

```bash
pip install opencv-python
```

Or:

```bash
python -m pip install opencv-python
```

---

### ❌ Camera Not Found

- Ensure webcam is connected
- Close other apps using the camera
- Try changing camera index:

```bash
python eyevision_ai_camera.py --camera 1
```

---

## 👨‍💻 Developer

**MD. Atiqul Islam (Atik)**

- 💼 Software Engineer
- 📧 Email: atik.cmttiu1001@gmail.com

---

## 🌟 Future Improvements

- Face recognition system
- AI object detection
- Emotion detection
- Motion tracking
- Security surveillance mode
- Recording feature

---

## 📜 License

This project is licensed under the MIT License.

---

## ❤️ Support

If you like this project:

⭐ Star the repository  
🍴 Fork the project  
📢 Share with others

---
