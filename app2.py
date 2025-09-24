from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#func to load gemini pro vision
model=genai.GenerativeModel("models/gemini-1.5-flash")

def get_gemenie_response(input,image,prompt):
    response=model.generate_content([input,image[0],prompt])
    return response.text

def input_image_details(uploaded_file):
    if uploaded_file is not None:
        #read the file into bytes
        bytes_data=uploaded_file.getvalue()

        image_parts =[
            {
                "mime_type": uploaded_file.type, #get the mime type of the uploaded file
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No image file uploaded")

 #Initialize Streamlit app
st.set_page_config(page_title="Multilanguage invoice extractor")
st.header("multilanguage invoice extractor")

input_text = st.text_input("Input prompt:", key="input")

uploaded_file = st.file_uploader("Choose an image of the invoice...", type=["jpg", "jpeg", "png"])
img = None  # use a different name than Image
if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption='Uploaded Image.', use_column_width=True)

submit = st.button("Tell me about the invoice")

input_prompt="""You are an expert in understanding invoices. we will upload a image as invoice
and you will have to answer any question based on the the uploaded invoice image"""

# If submit is clicked
if submit:
    image_data = input_image_details(uploaded_file)
    response= get_gemenie_response(input_prompt,image_data,input_text)
    st.subheader("The response is")
    st.write(response)