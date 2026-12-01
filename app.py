import streamlit as st
from openai import OpenAI

st.title("Manus AI - 9 Agents")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"],
)
task = st.text_input("Enter your Task?")

agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

def ask_ai(agent, task, previous):
    prompt = f"You are {agent} Agent. Task: {task}. Previous: {previous}."
    res = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct:free",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content

if st.button("Run 9 Agents"):
    previous = ""
    for agent in agents:
        with st.spinner(f"{agent} working..."):
            answer = ask_ai(agent, task, previous)
            st.subheader(f"{agent} Agent")
            st.write(answer)
            previous += answer + "\n"
    st.success("Done!")
