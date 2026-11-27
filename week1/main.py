import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).with_name(".env"))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in week1/.env.")

with genai.Client(api_key=api_key) as client:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="What is Deep Learning? Explain in simple words?",
    )

print("\nLLM Response:")
print(response.text)
