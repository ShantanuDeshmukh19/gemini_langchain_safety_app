import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from google.generativeai.types.safety_types import( HarmCategory, HarmBlockThreshold)
from dotenv import load_dotenv
load_dotenv()

st.title("Gemini Safety Test App")

gemini_api_key = os.getenv("GEMINI_API_KEY")
os.environ["GOOGLE_API_KEY"] = gemini_api_key


llm= ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
safety_settings = {
    HarmCategory.HARM_CATEGORY_HATE_SPEECH:       HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_HARASSMENT:        HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
})

user_input = st.text_input("Ask something:")

if st.button("Generate Response"):
    response = llm.invoke(user_input)
    st.write(response.text)
