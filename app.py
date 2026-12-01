
import streamlit as st
from PIL import Image
import numpy as np
import cv2
import os

from object_detection import detect_objects
from text_recognition import extract_text
from scene_description import describe_scene
from voice_assistant import make_speech


# Page Configuration
st.set_page_config(
    page_title="AI Visual Assistant",
    page_icon="👁️",
    layout="wide"
)

# Application Title
st.title("👁️ AI Visual Assistant")
st.subheader("See • Think • Speak")

st.write(
    "An AI-powered assistant that helps visually "
    "impaired users understand their surroundings."
)

st.info(
    "Demonstration prototype only. "
    "Do not rely on it for navigation or obstacle safety."
)

# Image Input
option = st.radio(
    "Choose Image Input",
    ["Upload Image", "Camera"]
)

uploaded_file = None

if option == "Upload Image":

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

else:

    uploaded_file = st.camera_input(
        "Capture an image"
    )


# Image Analysis
if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Selected Image",
        use_container_width=True
    )

    if st.button("Analyze Image"):

        image_np = np.array(image)

        with st.spinner("Analyzing image..."):

            objects = detect_objects(image_np)

            text = extract_text(image_np)

            description = describe_scene(
                objects,
                text
            )

        st.session_state["objects"] = objects
        st.session_state["text"] = text
        st.session_state["description"] = description
        st.session_state["image"] = image_np


# Display Results
if "description" in st.session_state:

    st.header("Analysis Results")

    # Object Detection
    st.subheader("1. Object Detection")

    objects = st.session_state["objects"]

    if objects:

        for obj in objects:

            st.write(
                f"• {obj['label']} - "
                f"{obj['position']} "
                f"({obj['confidence']:.0%})"
            )

    else:

        st.write("No objects detected.")

    # Text Recognition
    st.subheader("2. Text Recognition")

    text = st.session_state["text"]

    st.write(
        text if text else "No readable text found."
    )

    # Scene Description
    st.subheader("3. Scene Description")

    description = st.session_state["description"]

    st.success(description)

    # Voice Assistant
    st.subheader("4. Voice Assistant")

    if st.button("🔊 Listen"):

        speech_text = description

        if text:
            speech_text += ". The detected text is " + text

        audio_path = make_speech(speech_text)

        if audio_path and os.path.exists(audio_path):

            with open(audio_path, "rb") as audio:

                st.audio(
                    audio.read(),
                    format="audio/wav"
                )

        else:

            st.error("Unable to generate speech.")

    # Annotated Image
    if objects:

        annotated = st.session_state["image"].copy()

        for obj in objects:

            x1, y1, x2, y2 = obj["box"]

            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                (0, 180, 0),
                2
            )

            cv2.putText(
                annotated,
                obj["label"],
                (x1, max(20, y1 - 8)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 180, 0),
                2
            )

        st.subheader("5. Detected Objects")

        st.image(
            annotated,
            caption="Object Detection Results",
            use_container_width=True
        )
