import streamlit as st
import google.generativeai as genai

st.title("Manus AI - 9 Agents")
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

task = st.text_input("Enter your Task?")
agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

# Gemini eppudu model marchina, idi automatic ga kotha model ni pattukuntundi
MODELS_TO_TRY = ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-3-flash-preview", "gemini-1.5-flash"]

def ask_ai(agent, task, previous):
    prompt = f"You are {agent} Agent. Task: {task}. Previous: {previous}. Give short answer."
    for m in MODELS_TO_TRY:
        try:
            model = genai.GenerativeModel(m)
            res = model.generate_content(prompt)
            return res.text
        except Exception as e:
            continue
    return "All models busy, try again after 1 min."

if st.button("Run 9 Agents"):
    previous = ""
    for agent in agents:
        with st.spinner(f"{agent} working..."):
            answer = ask_ai(agent, task, previous)
            st.subheader(f"{agent} Agent")
            st.write(answer)
            previous += answer + "\n"
    st.success("Done!")
