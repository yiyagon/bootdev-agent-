from google import genai
import os
from dotenv import load_dotenv

# Load your API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# List all models your account supports
models = list(client.models.list())
for m in models:
    print(m.name)
