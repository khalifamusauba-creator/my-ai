import streamlit as st
import google.generativeai as genai

st.title("Garkuwan Imrana")

API_KEY = "AlzaSyAD2RGudjfODxvsWmuma8EZPdh9FjpYjRw"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

if prompt := st.chat_input("Sannu, tambayi komai..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        response = model.generate_content(prompt)
        st.markdown(response.text)
