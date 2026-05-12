import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

key = os.environ.get("GEMINI_API_KEY")
print("Key found?", key is not None)
if key:
    print("First few characters:", key[:8])
