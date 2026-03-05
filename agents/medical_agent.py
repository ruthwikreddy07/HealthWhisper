import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key from .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use the correct model
def get_medical_response(query):
    prompt = f"""
    You are a helpful rural healthcare assistant. Speak in simple language.
    Don't prescribe drugs. Focus on first aid, hygiene, and when to visit a doctor.

    Question: {query}
    """

    try:
        # Correct usage for latest Gemini API
        model = genai.GenerativeModel("models/gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn’t understand your question. Please try again."
