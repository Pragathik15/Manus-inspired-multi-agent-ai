import streamlit as st
import google.generativeai as genai
import time

st.set_page_config(page_title="Manus Inspired - Multi Agent AI", page_icon="🤖", layout="wide")
st.title("🤖 Manus Inspired - Multi Agent AI")
st.caption("Made by Pragathik15 | Powered by Google Gemini")

# API Setup
try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    model = genai.GenerativeModel("gemini-2.0-flash")
    AI_ON = True
except:
    AI_ON = False
    st.warning("⚠️ No API Key! Please add GEMINI_API_KEY in Secrets!")

agents = ["🔍 Researcher", "📊 Analyst", "✍️ Writer", "💻 Coder", "🎨 Designer", "📈 Planner", "🧠 Critic", "✅ Checker", "🏁 Finalizer"]

task = st.text_input("What is your Task?", placeholder="Ex: Best places in Tirupati")
run = st.button("Run Agents 🚀")

if run and task:
    if not AI_ON:
        st.error("First add Key in Secrets!")
    else:
        for agent in agents:
            with st.status(f"{agent} is working...", expanded=True) as s:
                try:
                    prompt = f"You are {agent} agent. Task: {task}. Give short, useful answer in simple English in 3-4 points."
                    res = model.generate_content(prompt)
                    st.write(res.text)
                except Exception as e:
                    st.write("Error: " + str(e))
                s.update(label=f"{agent} Done ✅", state="complete")
                time.sleep(0.5)
        st.balloons()
        st.success("🎉 All Agents Completed!")
