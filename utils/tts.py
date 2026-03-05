import pyttsx3
import uuid
import os

engine = pyttsx3.init()

def text_to_speech(text):
    if not os.path.exists("static"):
        os.makedirs("static")

    filename = f"audio_{uuid.uuid4().hex}.mp3"
    filepath = os.path.join("static", filename)
    engine.save_to_file(text, filepath)
    engine.runAndWait()
    return filepath  # ✅ Fixed return path
