import streamlit as st
import google.generativeai as genai

# 🔑 API KEY
genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel("gemini-1.5-flash")

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="centered"
)
# ---------------- THEME FIX ----------------
theme = st.sidebar.radio("🎨 Choose Theme", ["Light", "Dark"])

if theme == "Dark":
    st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp {
            background-color: white;
            color: black;
        }
        </style>
    """, unsafe_allow_html=True)
# ---------------- AESTHETIC UI ----------------
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fb;
    }
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #4A90E2;
    }
    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>📚 AI Study Assistant</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Your Smart AI Learning Companion</div>", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚡ Menu")
app_mode = st.sidebar.selectbox(
    "Choose Feature",
    ["💬 Chat Tutor", "📝 Notes Generator", "🎯 Quiz Generator"]
)

# ---------------- CHAT ----------------
if app_mode == "💬 Chat Tutor":
    st.header("💬 AI Tutor")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    user_input = st.text_input("Ask your question")

    if st.button("Ask AI"):
        if user_input:
            with st.spinner("Thinking... 🤖"):
                prompt = f"""
                You are an expert teacher.
                Give simple, clear, exam-ready explanation.

                Question: {user_input}
                """

                response = model.generate_content(prompt)
                answer = response.text

                st.session_state.chat.append((user_input, answer))

    for q, a in st.session_state.chat:
        st.markdown(f"**🧑 You:** {q}")
        st.markdown(f"**🤖 AI:** {a}")
        st.markdown("---")

# ---------------- NOTES ----------------
elif app_mode == "📝 Notes Generator":
    st.header("📝 Smart Notes Generator")

    topic = st.text_input("Enter Topic")

    if st.button("Generate Notes"):
        if topic:
            with st.spinner("Creating notes... 📄"):
                prompt = f"""
                Create detailed exam-ready notes.

                Topic: {topic}
                Include headings, bullets, and examples.
                """

                response = model.generate_content(prompt)
                st.success("Notes Generated!")
                st.write(response.text)

# ---------------- QUIZ ----------------
elif app_mode == "🎯 Quiz Generator":
    st.header("🎯 MCQ Quiz Generator")

    topic = st.text_input("Enter Topic")

    if st.button("Generate Quiz"):
        if topic:
            with st.spinner("Generating quiz... 🧠"):
                prompt = f"""
                Create 5 MCQs with answers.

                Topic: {topic}
                Format clearly.
                """

                response = model.generate_content(prompt)
                st.write(response.text)


                from flask import Flask, render_template

