🧠 Face Detection using OpenCV

👀 Overview

This project is a real-time face detection system built with Python and OpenCV.

It uses a Haar Cascade Classifier a pre-trained machine learning model — to detect human faces in live video from your webcam.

The program continuously captures frames from your camera, converts them to grayscale, detects faces, and highlights them with blue rectangles.

🚀 Features

✅ Real-time face detection via webcam

✅ Lightweight and efficient (optimized frame resolution)

✅ Uses OpenCV’s built-in Haar Cascade model

✅ Simple and beginner-friendly Python code

✅ Press ‘q’ to safely exit the program


🧩 Tech Stack

Component	Description

Language	Python 3

Library	OpenCV (cv2)

Algorithm	Haar Cascade Classifier

Environment	Works on Windows, macOS, and Linux

📁 Project Structure

Face Detection/

│

├── face_detector.py                                 # Main Python script

├── haarcascade_frontalface_default.xml              # Pre-trained model for face detection

└── README.md                                        # Project documentation

⚙️ Installation & Setup

1️⃣ Clone this repository

git clone https://github.com/Mohammed-habeeb78/face-detection-opencv.git

cd face-detection-opencv


2️⃣ Install dependencies

Make sure you have Python and pip installed, then run:

pip install opencv-python

3️⃣ Run the program

python face_detector.py

💡 How It Works

1️⃣ Load Haar Cascade Model

a = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


Loads the pre-trained model that knows what a human face looks like.

2️⃣ Open Webcam

b = cv2.VideoCapture(0)


Captures live video from your webcam.

3️⃣ Detect Faces

f = a.detectMultiScale(e, 1.3, 6)


Scans each frame for faces and returns their positions.

4️⃣ Draw Rectangles

cv2.rectangle(d_image, (x1, y1), (x1 + w1, y1 + h1), (255, 0, 0), 5)


Highlights detected faces with blue boxes.

5️⃣ Exit with 'Q'

Press the q key to quit the application safely.

👨‍💻 Author

Mohammed Habeeb Ur Rehman
