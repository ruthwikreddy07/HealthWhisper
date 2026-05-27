import sys
import os
sys.path.append(os.path.dirname(__file__))

from utils.tts import text_to_speech
from agents.medical_agent import get_medical_response
import webbrowser

def main():
    while True:
        query = input("Ask a medical question (or type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        # Get Gemini's AI response
        response = get_medical_response(query)
        print("\n🤖 AI Response:\n", response)

        # Convert to speech
        audio_url = text_to_speech(response)

        if audio_url:
            # Open the audio file in default player or browser
            audio_path = os.path.abspath(audio_url)
            webbrowser.open(f"file://{audio_path}")
        else:
            print("⚠️ Speech generation bypassed or failed. Outputting text only.")

if __name__ == "__main__":
    main()
