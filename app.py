import streamlit as st
from tone_rewriter import rewrite_text
from tts_generator import generate_audio_gtts
import os

st.set_page_config(page_title="EchoVerse 🎧", layout="centered")
st.title("🎧 EchoVerse – Free AI Audiobook Generator")

st.markdown("Convert your text into expressive audiobooks with customizable tone and downloadable audio – 100% free!")

# File upload or text input
upload = st.file_uploader("Upload a .txt file", type=["txt"])
user_text = ""

if upload:
    user_text = upload.read().decode("utf-8")
else:
    user_text = st.text_area("Or paste your text here:")

# Tone selection
tone = st.selectbox("Select Tone", ["Neutral", "Suspenseful", "Inspiring"])

if st.button("Rewrite & Generate Audio"):
    if user_text.strip() == "":
        st.warning("Please upload or paste some text.")
    else:
        rewritten_text = rewrite_text(user_text, tone)
        st.subheader("📝 Rewritten Text")
        st.write(rewritten_text)

        st.subheader("🔁 Original vs Rewritten")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Original Text**")
            st.text(user_text)
        with col2:
            st.markdown(f"**{tone} Version**")
            st.text(rewritten_text)

        # Generate audio
        filename = generate_audio_gtts(rewritten_text)
        st.audio(filename)
        with open(filename, "rb") as f:
            st.download_button("⬇️ Download MP3", f, file_name="audiobook.mp3")
