import streamlit as st
import whisper
import speech_recognition as sr
import tempfile

def record_and_transcribe():
    st.subheader("🎤 Voice Input")
    uploaded_audio = st.file_uploader("Upload a WAV or MP3 file", type=["wav", "mp3"])

    if uploaded_audio:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(uploaded_audio.read())
            tmp_path = tmp.name

        try:
            model = whisper.load_model("base")
            result = model.transcribe(tmp_path)
            return result["text"]
        except Exception:
            r = sr.Recognizer()
            with sr.AudioFile(tmp_path) as source:
                audio_data = r.record(source)
                return r.recognize_google(audio_data, language="en")
    return None
