from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GENAI_API_KEY"))

#func to load gemenie pro model and get response
model=genai.GenerativeModel("models/gemini-1.5-flash")
chat=model.start_chat(history=[])

def get_response(question):
    response=chat.send_message(question,stream=True)
    return response

#initialize our straemlit app
st.set_page_config(page_title="Q and A Demo")
st.header("gemini llm application")

#initialize session state for chat history if it dosen't exist
if "chat_history" not in st.session_state:
    st.session_state['chat_history'] = []

input=st.text_input("input:",key="input")
submit=st.button("ask the question")

if submit and input:
    response=get_response(input)
    #add user query and response to session chat history
    st.session_state['chat_history'].append(("you",input))
    st.subheader("the response is")
    for chunk in response:
        st.write(chunk.text)
        st.session_state['chat_history'].append(("Bot",chunk.text))
st.subheader("the chat hostory is")

for role,text in st.session_state['chat_history']:
    st.write(f"{role}: {text}")