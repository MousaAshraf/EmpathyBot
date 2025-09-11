import streamlit as st
import random

# Simple emotion detection (placeholder)
def detect_emotion(text):
    emotions = ["happy", "sad", "angry", "neutral"]
    return random.choice(emotions)

# Generate bot response
def generate_response(user_input):
    emotion = detect_emotion(user_input)
    reply = f"I sense you're feeling {emotion}. Tell me more!"
    return emotion, reply

# Render chat history
def render_chat(messages):
    for msg in messages:
        if msg["sender"] == "user":
            st.markdown(f"🧑 **You [{msg['time']}]**: {msg['text']}")
        else:
            st.markdown(f"🤖 **Bot [{msg['time']}] ({msg.get('emotion','')})**: {msg['text']}")
