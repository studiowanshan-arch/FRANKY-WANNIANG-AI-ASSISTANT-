import os
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("OPENROUTER_API_KEY")

if not key:
    print("API key kam shym la shem ha .env")
    raise SystemExit

url = "https://openrouter.ai/api/v1/chat/completions"

data = {
    "model": "google/gemma-3-4b-it",
    "messages": [
        {"role": "user", "content": "Hello Franky! Reply briefly."}
    ]
}

try:
    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        json=data,
        timeout=60
    )
    result = response.json()

    if response.ok:
        print("FRANKY:", result["choices"][0]["message"]["content"])
    else:
        print("API Error:", result)

except Exception as e:
    print("Connection Error:", e)
