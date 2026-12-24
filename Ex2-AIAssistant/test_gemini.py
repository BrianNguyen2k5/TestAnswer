import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
STATE_FILE = BASE_DIR / "gemini_state.json"

# Tải các biến môi trường từ thư mục gốc và Ex2-AIAssistant
load_dotenv(dotenv_path=ROOT_DIR / ".env")
load_dotenv(dotenv_path=BASE_DIR / ".env")

if not STATE_FILE.exists():
    print("Error: gemini_state.json not found. Please run uploader_gemini.py first.")
    exit(1)

with open(STATE_FILE, "r", encoding="utf-8") as f:
    state = json.load(f)

store_name = state.get("store_name")
if not store_name:
    print("Error: No store_name found in gemini_state.json. Run uploader_gemini.py first.")
    exit(1)

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY or API_KEY not set in environment or .env")
    exit(1)

client = genai.Client(api_key=api_key)

system_prompt = (
    "You are OptiBot, the customer-support bot for OptiSigns.com.\n"
    "• Tone: helpful, factual, concise.\n"
    "• Only answer using the uploaded docs.\n"
    "• Max 5 bullet points; else link to the doc.\n"
    "• Cite up to 3 \"Article URL:\" lines per reply."
)

model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
query = "How do I add a YouTube video?"

print(f"Sending query to Gemini ({model_name}) using File Search Store: {store_name}...")
print(f"Query: '{query}'\n")

try:
    # Sử dụng SDK GenAI chính thức để tương tác với mô hình thông qua công cụ File Search
    response = client.models.generate_content(
        model=model_name,
        contents=query,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[
                types.Tool(
                    file_search=types.FileSearch(
                        file_search_store_names=[store_name]
                    )
                )
            ]
        )
    )
    print("=== OPTIBOT RESPONSE ===")
    print(response.text)
    print("=========================")
except Exception as e:
    print(f"Error calling Gemini: {e}")
