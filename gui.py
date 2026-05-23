import streamlit as st
from PIL import Image
import cv2 as cv
import numpy as np

from displayTumor import DisplayTumor
# from predictTumor import predictTumor

st.set_page_config(
    page_title="Brain Tumor Detection",
    page_icon="🧠",
    layout="wide"
)

st.markdown(
    """
    <h1 style='text-align:center;color:white;background-color:blue;
    padding:15px;border-radius:10px;'>
    Brain Tumor Detection
    </h1>
    """,
    unsafe_allow_html=True
)

# Initialize DisplayTumor object
DT = DisplayTumor()

uploaded_file = st.file_uploader(
    "Upload MRI Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Uploaded MRI Scan")
        st.image(image, width=600)

    image_np = np.array(image)

    if image.mode == "RGB":
        mriImage = cv.cvtColor(image_np, cv.COLOR_RGB2BGR)
    else:
        mriImage = image_np

    DT.readImage(image)

    option = st.radio(
        "Select Operation",
        [
            "Detect Tumor",
            "View Tumor Region",
            "Symptoms"
        ]
    )

    # ----------------------------
    # Detect Tumor
    # ----------------------------
    if option == "Detect Tumor":

        if st.button("Run Detection"):

            # Uncomment when model is available
            # result = predictTumor(mriImage)

            # Example Dummy Result
            result = 0.8

            if result > 0.5:
                st.error("Tumor Detected")
            else:
                st.success("No Tumor Found")

    # ----------------------------
    # View Tumor Region
    # ----------------------------
    elif option == "View Tumor Region":

        if st.button("Show Tumor Region"):

            try:
                DT.removeNoise()
                processed_img = DT.displayTumor()

                st.subheader("Detected Tumor Region")

                if processed_img is not None:
                    st.image(processed_img, use_container_width=True)

            except Exception as e:
                st.error(f"Error: {e}")

    # ----------------------------
    # Symptoms
    # ----------------------------
    elif option == "Symptoms":

        st.subheader("Common Brain Tumor Symptoms")

        symptoms = [
            "Persistent Headaches",
            "Nausea and Vomiting",
            "Blurred Vision",
            "Difficulty Speaking",
            "Memory Problems",
            "Seizures",
            "Loss of Balance",
            "Weakness in Arms or Legs",
            "Personality Changes",
            "Hearing Problems"
        ]

        for symptom in symptoms:
            st.write("✅", symptom)

else:
    st.info("Please upload an MRI image to continue.")