import streamlit as st
from google import genai

# Get API Key from Secrets
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    API_KEY = ""

if not API_KEY:
    st.error("API Key missing! Add it in Secrets and Reboot")
    st.stop()

client = genai.Client(api_key=API_KEY)

st.title("Manus Inspired AI Agent 🤖")

task = st.text_input("Enter your Task? Ex: Best localities in India")

if st.button("Run Real AI"):
    with st.spinner("Gemini is thinking..."):
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"You are Manus AI agent. Do this task step by step: {task}"
        )
        st.success("Done! ✅")
        st.write(response.text)
