
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from google import genai

app = Flask(__name__)
CORS(app)

key = os.getenv("GEMINI_API_KEY")

if not key:
    raise RuntimeError("GEMINI_API_KEY ym pat don")

client = genai.Client(api_key=key)

SYSTEM = """
Phi dei FRANKY WANNIANG AI .
Jubab ha ka ktien Khasi haba lah.
Long uba sngewbha, uba stad bad uba batai bha.
Hikai step by step ïa ki beginner.
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    question = data.get("message", "").strip()

    if not question:
        return jsonify({"reply": "Sngewbha thoh jingkylli."}), 400

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=SYSTEM + "\n\nUser: " + question
        )

        return jsonify({
            "reply": response.text or "Ym shym la ioh jubab."
        })

    except Exception as e:
        return jsonify({"reply": "AI Error: " + str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

