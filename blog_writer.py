import os
import time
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

    # Validate prompt
    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty")

    for attempt in range(3):
        try:
            # Initialize Gemini client after validation
            client = genai.Client(api_key=API_KEY)

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                    top_p=0.9
                )
            )
            break

        except Exception as error:
            if attempt == 2:
                raise

            time.sleep(2 ** attempt)

            # Validate generated response
            if not response.text or not response.text.strip():
                raise ValueError("Gemini returned an empty response")

            return response.text

        except ValueError:
            raise

        except Exception as error:
            print(f"Gemini Error: {type(error).__name__}: {error}")

            raise RuntimeError(
                "Gemini API request failed. Check terminal for details."
            ) from error