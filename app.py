import streamlit as st
import cv2
import numpy as np

st.set_page_config(page_title="Face Detection App", page_icon="😊")

st.title("😊 Face Detection using OpenCV")
st.write("Upload an image and the app will detect faces using OpenCV Haar Cascade.")

# Load Haar Cascade
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Upload Image
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Convert uploaded file to OpenCV image
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Draw rectangles
    output_image = image.copy()

    for (x, y, w, h) in faces:
        cv2.rectangle(
            output_image,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

    # Convert BGR to RGB for Streamlit
    output_image = cv2.cvtColor(output_image, cv2.COLOR_BGR2RGB)

    st.image(
        output_image,
        caption=f"Detected Faces: {len(faces)}",
        use_container_width=True
    )

    st.success(f"Faces Detected: {len(faces)}")

    camera_image = st.camera_input("Take a picture")