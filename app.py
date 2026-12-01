import streamlit as st
from google import genai

st.set_page_config(page_title="Manus AI - 9 Agents", layout="wide")
st.title("Manus Inspired - 9 AI Agents")
st.write("Enter one task, 9 Agents will work together!")

# 1. API KEY FROM SECRETS
API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

# 2. TASK INPUT
task = st.text_input("Enter your Task?", placeholder="Example: Top 10 most beautiful countries")

# 3. DEFINE 9 AGENTS
AGENTS = [
    {"name": "1. Planner Agent", "role": "Create a step-by-step plan for the task"},
    {"name": "2. Researcher Agent", "role": "Collect important facts and information"},
    {"name": "3. Analyst Agent", "role": "Analyse the research and find the best points"},
    {"name": "4. Writer Agent", "role": "Write clear, detailed and engaging content"},
    {"name": "5. Coder Agent", "role": "If code is needed, write clean code, else give practical examples"},
    {"name": "6. Designer Agent", "role": "Give design, structure and presentation ideas"},
    {"name": "7. Reviewer Agent", "role": "Check for mistakes and missing points"},
    {"name": "8. Optimizer Agent", "role": "Improve the answer and make it perfect"},
    {"name": "9. Finalizer Agent", "role": "Give the final clean answer with a summary"},
]

# 4. RUN BUTTON
if st.button("Run 9 Agents"):
    if not task:
        st.warning("Please enter a task first!")
    else:
        all_results = ""
        progress = st.progress(0)

        for i, agent in enumerate(AGENTS):
            with st.spinner(f"{agent['name']} is working..."):
                prompt = f"""
                You are {agent['name']}.
                Your Role: {agent['role']}.
                User Task: {task}
                Previous Agents Work: {all_results}
                Do your job now in clear bullet points.
                """
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                st.subheader(agent['name'])
                st.write(response.text)
                all_results += f"\n{agent['name']}: {response.text}\n"

            progress.progress((i + 1) / 9)

        st.success("Done! All 9 Agents Finished!")
        st.balloons()
