from google import genai
import os

GEMINI_API_KEY = "AIzaSyB-fbwrxInKaGiqM9nLItCaGrepffQnfw8"
client = genai.Client(api_key=GEMINI_API_KEY)

try:
    for model in client.models.list():
        if "1.5-flash" in model.name.lower():
            print(model.name)
except Exception as e:
    print(f"Error: {e}")
