# Text-to-Speech Assistant (app.py)

import streamlit as st
from gtts import gTTS
import tempfile

st.set_page_config(page_title="Text-to-Speech Assistant", layout="centered")
st.title("🔊 Text-to-Speech Assistant")

text = st.text_area("Enter text to convert to speech:", height=200)
language = st.selectbox("Choose language:", ["en", "hi", "fr", "es", "de"])

if st.button("Convert to Speech"):
    if text:
        try:
            tts = gTTS(text=text, lang=language)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                tts.save(fp.name)
                st.audio(fp.name, format='audio/mp3')
                st.success("✅ Conversion successful! Play or download above.")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    else:
        st.warning("⚠️ Please enter some text first.")
