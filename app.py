import streamlit as st
from openai import OpenAI

st.title("Manus AI - 9 Agents")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"],
)
task = st.text_input("Enter your Task?")

agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

MODELS = [
    "openai/gpt-oss-20b:free",
    "deepseek/deepseek-chat-v3.1:free",
    "google/gemma-3-27b-it:free",
]

def ask_ai(agent, task, previous):
    prompt = f"You are {agent} Agent. Task: {task}. Previous: {previous}."
    for model in MODELS:
        try:
            res = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}]
            )
            return res.choices[0].message.content
        except Exception as e:
            continue
    return "All models busy, try again."

if st.button("Run 9 Agents"):
    previous = ""
    for agent in agents:
        with st.spinner(f"{agent} working..."):
            answer = ask_ai(agent, task, previous)
            st.subheader(f"{agent} Agent")
            st.write(answer)
            previous += answer + "\n"
    st.success("Done!")
