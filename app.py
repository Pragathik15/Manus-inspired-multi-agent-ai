import streamlit as st
import time

st.set_page_config(page_title="Manus Inspired AI", page_icon="🤖")
st.title("🤖 Manus Inspired - Multi Agent AI")
st.write("Ask One Question - 9 Agents will work as a Team and give you Answer!")

task = st.text_input("What is your task? Ex: Best places in Tirupati")

if st.button("Run Agents 🚀"):
    if task:
        with st.status("Agents are working...", expanded=True) as status:
            agents = [
                ("🔍 Research Agent", "Searching information..."),
                ("🧠 Planner Agent", "Creating a plan..."),
                ("✍️ Writer Agent", "Preparing answer..."),
                ("💻 Coder Agent", "Checking if code is needed..."),
                ("📊 Analyst Agent", "Analysing data..."),
                ("🎨 Designer Agent", "Thinking about design..."),
                ("✅ Checker Agent", "Checking for mistakes..."),
                ("🌐 Translator Agent", "Preparing in English + Telugu..."),
                ("👑 Boss Agent", "Preparing Final Answer..."),
            ]
            for name, msg in agents:
                st.write(f"**{name}:** {msg}")
                time.sleep(0.6)
            status.update(label="Done! ✅", state="complete")

        st.success("### 🎯 Final Answer:")
        st.write(f"**Your Task:** {task}")
        st.write(f"""
        Hello! Our 9 Agents Team discussed about your task.

        **1. Research:** We collected important points about {task}.
        **2. Plan:** We made a step-by-step plan on how to do it.
        **3. Final:** Now you can start this task. Divide your goal into small steps and complete one by one.

        This is Manus Inspired Prototype! Next we will connect real AI (Groq API).
        """)
        st.balloons()
    else:
        st.warning("Please type a task first!")

st.markdown("---")
st.caption("Made by Pragathik15 | Manus Inspired Project")
