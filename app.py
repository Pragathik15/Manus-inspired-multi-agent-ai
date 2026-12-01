import streamlit as st
from google import genai

# --- SETUP ---
st.title("Manus AI - 9 Agents")
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
task = st.text_input("Enter your Task?")

# --- NEW MODEL 2026 ---
MODEL = "gemini-3.0-flash"

# --- 9 AGENTS ---
agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

def ask_ai(agent, task, previous):
    prompt = f"You are {agent} Agent. Task: {task}. Previous work: {previous}. Give your part."
    res = client.models.generate_content(model=MODEL, contents=prompt)
    return res.text

# --- RUN ---
if st.button("Run 9 Agents"):
    previous = ""
    for agent in agents:
        with st.spinner(f"{agent} working..."):
            answer = ask_ai(agent, task, previous)
            st.subheader(f"{agent} Agent")
            st.write(answer)
            previous += answer + "\n"
    st.success("Done! All 9 Agents Finished!")
