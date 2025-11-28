import logging
from typing import Any, Dict, List, Optional
from .base import get_gemini_client
import google.generativeai as genai

# Configure logging
logger = logging.getLogger(__name__)

async def gemini_chat(messages: List[Dict[str, str]], model: str = "gemini-2.0-flash-exp") -> str:
    """
    Performs a chat completion using Google Gemini API.
    
    Args:
        messages: An array of message objects with role and content
        model: The Gemini model to use for the completion
    
    Returns:
        The chat completion result
    """
    try:
        client = get_gemini_client()
        
        # Convert messages to Gemini format
        # Gemini uses a simpler format - we'll combine messages into a single prompt
        # and use the chat interface
        gemini_model = client.GenerativeModel(model)
        
        # Build conversation history
        chat_history = []
        user_message = None
        
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            
            if role == "system":
                # System messages can be prepended to the first user message
                if not chat_history:
                    chat_history.append({
                        "role": "user",
                        "parts": [f"System instruction: {content}"]
                    })
                    chat_history.append({
                        "role": "model",
                        "parts": ["Understood."]
                    })
            elif role == "user":
                user_message = content
            elif role == "assistant":
                if user_message:
                    chat_history.append({
                        "role": "user",
                        "parts": [user_message]
                    })
                    user_message = None
                chat_history.append({
                    "role": "model",
                    "parts": [content]
                })
        
        # Start chat with history
        chat = gemini_model.start_chat(history=chat_history)
        
        # Send the final user message if exists
        if user_message:
            response = chat.send_message(user_message)
        else:
            # If no user message, just get the last message from history
            response = chat.send_message("Continue")
        
        return response.text
        
    except Exception as e:
        logger.error(f"Error in Gemini chat: {str(e)}")
        raise e


async def gemini_multimodal(
    messages: List[Dict[str, Any]], 
    model: str = "gemini-2.0-flash-exp"
) -> str:
    """
    Performs a multimodal chat completion using Google Gemini API.
    Supports text and images.
    
    Args:
        messages: An array of message objects with role, content, and optional images
        model: The Gemini model to use for the completion
    
    Returns:
        The chat completion result
    """
    try:
        client = get_gemini_client()
        gemini_model = client.GenerativeModel(model)
        
        # Build the prompt with multimodal content
        parts = []
        
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            images = msg.get("images", [])
            
            if role == "system":
                parts.append(f"System instruction: {content}")
            elif role == "user":
                if content:
                    parts.append(content)
                
                # Add images if present
                for image_data in images:
                    # image_data can be a URL, file path, or base64 encoded data
                    # For now, we'll handle it as-is and let Gemini SDK process it
                    parts.append(image_data)
        
        # Generate response
        response = gemini_model.generate_content(parts)
        
        return response.text
        
    except Exception as e:
        logger.error(f"Error in Gemini multimodal: {str(e)}")
        raise e
