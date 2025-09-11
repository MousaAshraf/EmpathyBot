import streamlit as st
import datetime
from utils import stt, tts, ui

st.set_page_config(page_title="Emotion Chatbot", page_icon="🎭", layout="centered")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "username" not in st.session_state:
    st.session_state.username = None

if not st.session_state.username:
    st.session_state.username = st.text_input("👋 Enter your name to start:")
    if st.session_state.username:
        st.success(f"Hello {st.session_state.username}! How are you feeling today?")
    st.stop()

st.title("🎭 Emotion-Aware Chatbot")

user_input = st.chat_input("Type your message or use voice...")

audio_text = stt.record_and_transcribe()
if audio_text:
    user_input = audio_text

if user_input:
    st.session_state.messages.append({
        "sender": "user",
        "text": user_input,
        "time": datetime.datetime.now().strftime("%H:%M")
    })

    emotion, reply = ui.generate_response(user_input)

    st.session_state.messages.append({
        "sender": "bot",
        "text": reply,
        "emotion": emotion,
        "time": datetime.datetime.now().strftime("%H:%M")
    })

    tts.speak(reply)

ui.render_chat(st.session_state.messages)

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.experimental_rerun()
