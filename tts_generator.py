from gtts import gTTS
import os
import uuid

def generate_audio_gtts(text):
    filename = f"output/audio_{uuid.uuid4().hex[:8]}.mp3"
    tts = gTTS(text)
    tts.save(filename)
    return filename
