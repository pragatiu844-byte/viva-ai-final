import streamlit as st
import pandas as pd
import random

# Page config
st.set_page_config(page_title="Viva AI - Employee Assistant", page_icon="💼", layout="centered")

# Title
st.title("💼 Viva AI")
st.subheader("Your Smart Employee Assistant")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mode" not in st.session_state:
    st.session_state.mode = "Main Menu"

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Sidebar for mode selection
with st.sidebar:
    st.header("💬 Choose Mode")
    if st.button("💬 HR & Policies"):
        st.session_state.mode = "HR & Policies"
        st.session_state.messages = []
    if st.button("📄 Report Generator"):
        st.session_state.mode = "Report Generator"
        st.session_state.messages = []
    if st.button("🧘 Stress Relief"):
        st.session_state.mode = "Stress Relief"
        st.session_state.messages = []
    if st.button("🎯 Career Growth"):
        st.session_state.mode = "Career Growth"
        st.session_state.messages = []
    if st.button("🌍 Multilingual"):
        st.session_state.mode = "Multilingual"
        st.session_state.messages = []
    if st.button("🏠 Main Menu"):
        st.session_state.mode = "Main Menu"
        st.session_state.messages = []

# Main Menu
if st.session_state.mode == "Main Menu":
    st.write("Hello! I'm Viva AI, your intelligent assistant for work.")
    st.write("Choose a mode from the sidebar to get started:")
    st.write("""
    - 💬 HR & Policies – Get instant answers
    - 📄 Report Generator – Create reports in seconds
    - 🧘 Stress Relief – Relax with guided breathing
    - 🎯 Career Growth – Plan your future (RBI, IES, PhD)
    - 🌍 Multilingual – Chat in Hindi or English
    """)

# HR & Policies
elif st.session_state.mode == "HR & Policies":
    user_input = st.chat_input("Ask about HR policies...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        response = "I'm checking our HR database... Yes, you're eligible for 15 days of paid leave per year. Would you like to apply?"
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("user"):
            st.write(user_input)
        with st.chat_message("assistant"):
            st.write(response)

# Report Generator
elif st.session_state.mode == "Report Generator":
    st.write("Generate a report:")
    report_type = st.selectbox("Select report type:", ["Sales", "Attendance", "Performance"])
    if st.button("Generate Report"):
        st.session_state.messages.append({"role": "user", "content": f"Generate {report_type} report"})
        df = pd.DataFrame({
            "Metric": ["Target", "Achieved", "Gap"],
            "Value": [100, 85, 15]
        })
        st.table(df)
        st.download_button("Download Report", data=df.to_csv(index=False), file_name=f"{report_type}_report.csv")
        st.session_state.messages.append({"role": "assistant", "content": f"{report_type} report generated!"})

# Stress Relief
elif st.session_state.mode == "Stress Relief":
    st.write("Let’s relax together.")
    if st.button("🧘 Start 1-Minute Breathing"):
        st.write("Breathe in... (4 sec)")
        st.progress(25)
        st.write("Hold... (4 sec)")
        st.progress(50)
        st.write("Breathe out... (4 sec)")
        st.progress(75)
        st.write("Hold... (4 sec)")
        st.progress(100)
        st.success("Great job! You just completed a breathing exercise.")

# Career Growth
elif st.session_state.mode == "Career Growth":
    st.write("Let’s plan your future!")
    option = st.radio("Choose path:", ["RBI", "IES Officer", "PhD"])
    if option == "RBI":
        st.write("For RBI Grade B: Complete MA Economics, then prepare for Phase 1 & 2 exams.")
    elif option == "IES Officer":
        st.write("For IES: Focus on economics, statistics, and government policy. Appear for ESE.")
    elif option == "PhD":
        st.write("For PhD: Excel in MA, publish research, connect with professors.")

# Multilingual
elif st.session_state.mode == "Multilingual":
    lang = st.radio("Choose language:", ["English", "Hindi"])
    if lang == "Hindi":
        st.write("नमस्ते! मैं आपकी मदद के लिए यहाँ हूँ।")
    else:
        st.write("Hello! I'm here to help you.")
