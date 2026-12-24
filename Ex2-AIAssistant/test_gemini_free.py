import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY or API_KEY not set in environment or .env")
    exit(1)
client = genai.Client(api_key=api_key)

BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR / "gemini_state.json"
combined_json_path = BASE_DIR / "combined_knowledge_base.json"

if not combined_json_path.exists():
    print("Error: combined_knowledge_base.json not found. Run uploader_gemini.py first.")
    exit(1)

system_prompt = (
    "You are OptiBot, the customer-support bot for OptiSigns.com.\n"
    "• Tone: helpful, factual, concise.\n"
    "• Only answer using the uploaded docs.\n"
    "• Max 5 bullet points; else link to the doc.\n"
    "• Cite up to 3 \"Article URL:\" lines per reply."
)

query = "How do I add a YouTube video?"

print("Step 1: Uploading combined knowledge base to Gemini Files API (Free Tier)...")
uploaded_file = client.files.upload(file=combined_json_path)
print(f"Uploaded File Name: {uploaded_file.name}, State: {uploaded_file.state}")

# Đợi file xử lý xong và sẵn sàng
print("Waiting for file to be processed...")
while uploaded_file.state.name == "PROCESSING":
    time.sleep(2)
    uploaded_file = client.files.get(name=uploaded_file.name)
    
if uploaded_file.state.name == "FAILED":
    print("File processing failed.")
    exit(1)

print("\nStep 2: Sending query to Gemini with the uploaded knowledge base...")
try:
    response = client.models.generate_content(
        model='gemini-flash-latest',
        contents=[
            uploaded_file,
            query
        ],
        config=types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )
    print("\n=== OPTIBOT RESPONSE (FREE WORKAROUND) ===")
    print(response.text)
    print("==========================================")
    
finally:
    # Dọn dẹp file đã upload để giữ tài khoản sạch sẽ
    print(f"\nDeleting uploaded file: {uploaded_file.name}...")
    client.files.delete(name=uploaded_file.name)
    print("File deleted.")
