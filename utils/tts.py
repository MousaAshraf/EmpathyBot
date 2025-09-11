from gtts import gTTS
import os
import streamlit as st

def speak(text, lang="en"):
    tts = gTTS(text=text, lang=lang)
    filename = "output.mp3"
    tts.save(filename)
    st.audio(filename, format="audio/mp3")
