import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment variables")

_client = Groq(api_key=GROQ_API_KEY)

def groq_client():
    """
    Returns Groq LLM client
    Used in services layer
    """
    return _client
