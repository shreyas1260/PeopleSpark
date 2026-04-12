from google import genai
import os
import json

GEMINI_API_KEY = "AIzaSyB-fbwrxInKaGiqM9nLItCaGrepffQnfw8"
client = genai.Client(api_key=GEMINI_API_KEY)

try:
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents="Hello, say test."
    )
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
