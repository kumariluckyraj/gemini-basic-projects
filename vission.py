from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to load Gemini Pro model and get responses
model = genai.GenerativeModel("models/gemini-1.5-flash")

def get_gemenie_response(input_text, image_file):
    if input_text != "":
        response = model.generate_content([input_text, image_file])
    else:
        response = model.generate_content(image_file)
    return response.text

# Initialize Streamlit app
st.set_page_config(page_title="Gemini Image Demo")
st.header("Gemini Application")

input_text = st.text_input("Input:", key="input")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
img = None  # use a different name than Image
if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption='Uploaded Image.', use_column_width=True)

submit = st.button("Tell me about the image")

# If submit is clicked
if submit:
    if img is None and input_text == "":
        st.warning("Please provide input text or upload an image!")
    else:
        response = get_gemenie_response(input_text, img)
        st.subheader("The response is")
        st.write(response)
