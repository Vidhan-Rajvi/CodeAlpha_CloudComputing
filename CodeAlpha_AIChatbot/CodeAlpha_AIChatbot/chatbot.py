import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

# System prompt — gives the bot a professional persona
SYSTEM_PROMPT = """You are CodeAlpha AI Assistant — a smart, helpful, and professional AI chatbot.
You provide clear, concise, and accurate responses.
You are friendly, engaging, and always try to be genuinely helpful.
If you don't know something, you say so honestly.
Keep responses well-formatted using markdown where appropriate."""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_PROMPT
)

# Keep a in-memory chat session for multi-turn conversation context
chat_session = model.start_chat(history=[])


def get_response(user_message: str) -> str:
    """Send message to Gemini and return the response text."""
    try:
        response = chat_session.send_message(user_message)
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "ResourceExhausted" in error_msg:
            return "⚠️ Too many requests, please try again in a moment."
        return f"⚠️ Error: {error_msg}"


def reset_chat_session():
    """Reset the in-memory chat session."""
    global chat_session
    chat_session = model.start_chat(history=[])
