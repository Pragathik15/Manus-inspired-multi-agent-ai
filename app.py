import streamlit as st
import google.generativeai as genai

st.title("Manus AI - 9 Agents")

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.0-flash")

task = st.text_input("Enter your Task?")
agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

if st.button("Run 9 Agents"):
    previous = ""
    for agent in agents:
        with st.spinner(f"{agent} working..."):
            prompt = f"You are {agent} Agent. Task: {task}. Previous work: {previous}. Give short answer."
            try:
                res = model.generate_content(prompt)
                answer = res.text
            except Exception as e:
                answer = f"Error: {e}"
            st.subheader(f"{agent} Agent")
            st.write(answer)
            previous += answer + "\n"
    st.success("Done!")
