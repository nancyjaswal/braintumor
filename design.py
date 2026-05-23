import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Brain Tumor Detection App",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: teal;
}
h1 {
    text-align:center;
    color:white;
}
.result-box{
    padding:10px;
    border-radius:10px;
    background-color:white;
    font-size:20px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    "<h1>BRAIN TUMOR DETECTION APP</h1>",
    unsafe_allow_html=True
)

# Buttons Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    uploaded_file = st.file_uploader(
        "Browse Image",
        type=["jpg", "jpeg", "png"]
    )

with col2:
    detect_btn = st.button("DETECTION")

with col3:
    reset_btn = st.button("RESET")

with col4:
    exit_btn = st.button("EXIT")

# Image Display Section
st.markdown("---")

if uploaded_file:
    image = Image.open(uploaded_file)
else:
    image = Image.open("oi.jpg")  # default image

st.image(
    image,
    caption="MRI Scan",
    width=560
)

# Radio Buttons
st.markdown("##")

option = st.radio(
    "Select Option",
    ["DETECT TUMOR", "VIEW TUMOR REGION"],
    horizontal=True
)

# Detection Logic
result = ""

if detect_btn:

    # Replace with your ML model prediction
    prediction = 1

    if prediction == 1:
        result = "Tumor Detected"
        st.error(result)
    else:
        result = "No Tumor Found"
        st.success(result)

# View Tumor Region
if option == "VIEW TUMOR REGION":

    if st.button("Show Tumor Region"):

        # Add segmentation code here
        st.image(
            image,
            caption="Tumor Region",
            width=560
        )

# Detection Result
st.markdown("### DETECTION RESULT")

if result:
    st.markdown(
        f'<div class="result-box">{result}</div>',
        unsafe_allow_html=True
    )

# Reset
if reset_btn:
    st.rerun()

# Exit
if exit_btn:
    st.warning("Close the browser tab to exit the application.")