import streamlit as st
from google import genai

# --- SETUP ---
st.title("Manus AI - 9 Agents")
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
task = st.text_input("Enter your Task?")

# --- 9 AGENTS LIST ---
agents = ["Planner", "Researcher", "Analyst", "Writer", "Coder", "Designer", "Reviewer", "Optimizer", "Finalizer"]

# --- ONE FUNCTION FOR ALL AGENTS ---
def ask_ai(agent, task, previous):
    prompt = f"You are {agent} Agent. Task: {task}. Previous work: {previous}. Give your part."
    try:
        res = client.models.generate_content(model="gemini-1.5-flash", contents=prompt)
        return res.text
    except Exception as e:
        return f"Error: {e}"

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
