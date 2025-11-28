import logging
from typing import Any, Dict
from contextvars import ContextVar
import google.generativeai as genai

# Configure logging
logger = logging.getLogger(__name__)

GEMINI_API_BASE_URL = "https://generativelanguage.googleapis.com"

# Context variable to store the API key for each request
auth_token_context: ContextVar[str] = ContextVar('auth_token')

def get_api_key() -> str:
    """Get the API key from context."""
    try:
        return auth_token_context.get()
    except LookupError:
        raise RuntimeError("API key not found in request context")

def get_gemini_client():
    """Get configured Gemini client with API key from context."""
    api_key = get_api_key()
    genai.configure(api_key=api_key)
    return genai
