import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print("API Key loaded:", bool(api_key))
genai.configure(api_key=api_key)
print([m.name for m in genai.list_models()])