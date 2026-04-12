from google import genai
import os

GEMINI_API_KEY = "AIzaSyB-fbwrxInKaGiqM9nLItCaGrepffQnfw8"
client = genai.Client(api_key=GEMINI_API_KEY)

try:
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Say hello"
    )
    print(f"Success: {response.text}")
except Exception as e:
    print(f"Error: {e}")
