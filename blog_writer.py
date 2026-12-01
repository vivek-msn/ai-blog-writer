import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Get Gemini configuration
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")

# Initialize Gemini client
client = genai.Client(
    api_key=API_KEY
)

def generate_blog_content(prompt: str) -> str:
    """
    Sends a prompt to Gemini and returns generated text.
    """

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env file")
    
    if not MODEL_NAME:
        raise ValueError("GEMINI_MODEL is missing in .env file")

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.7,
            max_output_tokens=2000,
            top_p=0.9
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text