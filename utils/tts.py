import pyttsx3
import uuid
import os

engine = None

def text_to_speech(text):
    global engine
    if engine is None:
        try:
            engine = pyttsx3.init()
        except Exception as e:
            print("⚠️ Warning: Failed to initialize pyttsx3 TTS engine:", str(e))
            return None

    if not os.path.exists("static"):
        os.makedirs("static")

    filename = f"audio_{uuid.uuid4().hex}.wav"
    filepath = os.path.join("static", filename)
    try:
        engine.save_to_file(text, filepath)
        engine.runAndWait()
        return filepath
    except Exception as e:
        print("❌ Error during speech synthesis or file save:", str(e))
        return None

