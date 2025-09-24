from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#func to load gemenie pro model and get responses
model=genai.GenerativeModel("gemini-1.5-flash")
def get_gemenie_response(question):
    response=model.generate_content(question)
    return response.text

#initialize our stramlit app
st.set_page_config(page_title="Q and A Demo")

st.header("Gemini LLM Application")

input=st.text_input("Input:",key="input")
submit=st.button("ask the question")

#when user clicks the button
if submit:
    response=get_gemenie_response(input)
    st.subheader("The response is")
    st.write(response)
    