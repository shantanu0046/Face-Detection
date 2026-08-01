import cv2
import matplotlib.pyplot as plt
print(cv2.__file__)
print(cv2.__version__)
print(hasattr(cv2, "CascadeClassifier"))

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

face_detector = cv2.CascadeClassifier(cascade_path)

print("Face detector loaded:", not face_detector.empty())
print(cv2.data.haarcascades)

import os
import urllib.request

MY_IMAGE = "my_Image.jpg"
FALLBACK_IMAGE = "sample_face.jpg"
FALLBACK_URL = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"

if os.path.exists(MY_IMAGE):
    image_path = MY_IMAGE
    print("Using your image.")
else:
    if not os.path.exists(FALLBACK_IMAGE):
        print("Downloading sample image...")
        urllib.request.urlretrieve(FALLBACK_URL, FALLBACK_IMAGE)

    image_path = FALLBACK_IMAGE
    print("Using sample image.")

image = cv2.imread(image_path)

if image is None:
    print("Failed to load image.")
else:
    print("Image loaded:", image_path)
    print("Image shape:", image.shape)


    cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Webcam started successfully.")

if image is None:
    print("No image available. Re-run the acquisition cell above.")
else:
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_detector.detectMultiScale(
        gray_image,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    print("Faces detected:", len(faces))

if image is not None:
    output_image = image.copy()

    for (x, y, w, h) in faces:
        cv2.rectangle(
            output_image,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

    output_rgb = cv2.cvtColor(
        output_image,
        cv2.COLOR_BGR2RGB
    )

    plt.figure(figsize=(10, 7))
    plt.imshow(output_rgb)
    plt.axis("off")
    plt.title(f"Detected Faces: {len(faces)}")
    plt.show()


    