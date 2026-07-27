import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv(".env")

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.title("Gemini Chat")

user_input = st.text_input("You:")

if user_input:

    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        input=user_input
    )

    st.write("Gemini:", interaction.output_text)