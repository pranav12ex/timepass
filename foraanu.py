import streamlit as st

# Page config
st.set_page_config(page_title="Do You Love Me?", layout="centered")

# CSS for pinkish background and vibrant buttons
st.markdown("""
    <style>
    .stApp {
        background-color: #ffb6c1; /* Light pink background */
        color: #ff1493; /* Deep pink text */
        font-family: 'Comic Sans MS', cursive, sans-serif;
    }
    .stButton>button {
        background-color: #ff69b4;
        color: white;
        font-size: 20px;
        border-radius: 10px;
        padding: 10px 24px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #ff1493;
    }
    </style>
""", unsafe_allow_html=True)

# App logic
if "stage" not in st.session_state:
    st.session_state.stage = 1

if st.session_state.stage == 1:
    st.markdown("<h1 style='text-align:center;'>Do you ❤️ me? 😊</h1>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes 💖"):
            st.session_state.stage = "hooray"
    with col2:
        if st.button("No 💔"):
            st.session_state.stage = 2

elif st.session_state.stage == 2:
    st.markdown("<h1 style='text-align:center;'>8 ? 🤔</h1>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes I love you 💕"):
            st.session_state.stage = "hooray"
    with col2:
        if st.button("No I don't love you 😢"):
            st.session_state.stage = "call"

# Stage outputs
if st.session_state.stage == "hooray":
    st.balloons()
    st.success("🎉 Yay! I knew it! Love you too ❤️")

elif st.session_state.stage == "call":
    st.error("📞 Call me right now!")
