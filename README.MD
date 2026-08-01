# Face Detection using OpenCV

A simple Face Detection web application built with **Python**, **OpenCV**, and **Streamlit**. This project detects human faces in uploaded images using OpenCV's pre-trained Haar Cascade Classifier and highlights them with bounding boxes.

---

## Features

- Detects faces in uploaded images
- Draws bounding boxes around detected faces
- Displays the total number of faces detected
- Simple and user-friendly Streamlit interface
- Uses OpenCV Haar Cascade for face detection

---

## Technologies Used

- Python
- OpenCV
- Streamlit
- NumPy

---

## Project Structure

```
Face-Detection/
│── app.py
│── Maincode.py
│── requirements.txt
│── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Face-Detection.git
```

### Move into the project directory

```bash
cd Face-Detection
```

### Install the required libraries

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## How It Works

1. Upload an image.
2. The image is converted to grayscale.
3. OpenCV's Haar Cascade classifier scans the image for faces.
4. Detected faces are highlighted with blue bounding boxes.
5. The processed image along with the total face count is displayed.

---

## Future Improvements

- Webcam face detection
- Face recognition
- Emotion detection
- Smile and eye detection
- Real-time video face detection

---

## Requirements

- Python 3.10+
- Streamlit
- OpenCV
- NumPy

---

## Author

**Shantanu Srivastav**

Aspiring Data Analyst | Software Engineer | Machine Learning Enthusiast

GitHub: https://github.com/shantanu0046

LinkedIn: www.linkedin.com/in/shantanu-srivastav-241ab3217