from flask import request, jsonify
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse
from utils.speech_to_text import transcribe_audio
from agents.medical_agent import get_medical_response
import tempfile
import os
import requests
import subprocess

from dotenv import load_dotenv
load_dotenv()

from flask import Blueprint
voice_bp = Blueprint('voice_bp', __name__)

@voice_bp.route("/voice", methods=["POST"])
def voice():
    response = VoiceResponse()
    response.say("Please describe your symptoms after the beep.")
    response.record(
        max_length=10,
        timeout=3,
        play_beep=True,
        action="/process"
    )
    return str(response)

@voice_bp.route("/process", methods=["POST"])
def process():
    recording_url = request.form["RecordingUrl"] + ".wav"
    print(f"🔊 Recording URL: {recording_url}")

    # Download the audio file
    client = Client()
    response = requests.get(recording_url, auth=(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN")))

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_input:
        temp_input.write(response.content)
        input_path = temp_input.name

    print(f"✅ Twilio audio saved: {input_path}")

    # Convert Twilio's audio format to standard PCM WAV using ffmpeg
    output_path = input_path.replace(".wav", "_converted.wav")
    try:
        subprocess.run([
            "ffmpeg", "-y",
            "-i", input_path,
            "-ar", "16000",
            "-ac", "1",
            "-c:a", "pcm_s16le",
            output_path
        ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"🔄 Audio converted to: {output_path}")
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print("⚠️ FFmpeg conversion not available or failed, attempting to use original audio directly:", str(e))
        import shutil
        try:
            shutil.copyfile(input_path, output_path)
            print("ℹ️ Copied original WAV directly for transcription attempt.")
        except Exception as copy_err:
            print("❌ Failed to copy original audio file:", str(copy_err))
            return "Error processing audio", 500

    # Transcribe and generate medical response
    try:
        transcript = transcribe_audio(output_path)
        print(f"📝 Transcript: {transcript}")
        response_text = get_medical_response(transcript)
        print(f"🤖 AI Response: {response_text}")
        
        twiml = VoiceResponse()
        twiml.say(response_text)
        return str(twiml)
    except Exception as e:
        print("❌ Error in transcription or Gemini response:", str(e))
        return "Error in processing", 500
