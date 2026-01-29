import streamlit as st

# ✅ Always initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- HOME PAGE ----------
def home_page():
    st.title("🌾 AgroFix AI")
    st.subheader("Smart Farming Assistant for Tamil Nadu Farmers")

    st.markdown("""
    ### Features
    - 🌱 Crop guidance
    - 🧪 Pesticide advice
    - 🌦 Weather alerts
    - 🗣 Tamil language support
    """)

    if st.button("Login"):
        st.session_state.page = "login"
        st.rerun()

# ---------- LOGIN PAGE ----------
def login_page():
    st.title("🔐 Login")

    st.info("Demo Login → Username: vivasayi | Password: 1234")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Submit"):
        if username == "vivasayi" and password == "1234":
            st.success("Login successful!")
            st.session_state.page = "dashboard"
            st.rerun()
        else:
            st.error("Invalid username or password")

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()

# ---------- DASHBOARD ----------
def dashboard_page():
    st.title("🤖 AgroFix AI – Farmer Assistant")
    st.success("Welcome, Vivasayi 🌾")

    st.write("Ask anything about crops, pests, weather, or fertilizers.")

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_input = st.chat_input("Type your farming question here...")

    if user_input:
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        ai_reply = f"🌱 You asked: **{user_input}**\n\nAI farming guidance will appear here."

        st.session_state.messages.append(
            {"role": "assistant", "content": ai_reply}
        )

        st.rerun()

    if st.button("🚪 Logout"):
        st.session_state.page = "home"
        st.session_state.messages = []
        st.rerun()

# ---------- PAGE ROUTER ----------
if st.session_state.page == "home":
    home_page()
elif st.session_state.page == "login":
    login_page()
elif st.session_state.page == "dashboard":
    dashboard_page()