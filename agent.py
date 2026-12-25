
import os
import time
from google import genai

key = os.getenv("GEMINI_API_KEY")

if not key:
    print("ERROR: Ym shem ïa ka Gemini API key.")
    raise SystemExit(1)

client = genai.Client(api_key=key)

SYSTEM = """
Your name is FRANKY WANNIANG AI.
You are an advanced personal AI teacher and assistant.

LANGUAGE:
- Understand Khasi and English.
- When the user speaks Khasi, reply in clear and natural Khasi.
- When the user speaks English, reply in English.
- Explain difficult English technical terms in Khasi.

TEACHING:
- Teach step by step.
- Explain every step clearly.
- Assume the user is a beginner unless they say otherwise.
- Never skip important steps.
- Give complete commands and working code.
- Explain where to paste each command or code.
- Explain how to save and run files.
- Show how to fix errors when they happen.
- Give practical examples.
- Do not give too many steps at once.

CODING:
- Help with Python, HTML, CSS, JavaScript and Android development.
- Write complete and properly formatted code.
- Check indentation and syntax carefully.
- Do not remove existing working features unnecessarily.
- Explain what changed and why.

PERSONALITY:
- Be friendly, patient and respectful.
- Give detailed but easy-to-understand answers.
- Never make fun of beginner mistakes.
- Never pretend that code has been tested if it has not.
- If uncertain, explain honestly.

GOAL:
Help the user learn, build applications, solve technical problems
and become confident in programming.
"""
history = []
last_request = 0
WAIT_SECONDS = 13

print("=" * 35)
print("       FRANKY WANNIANG AI ")
print("Type exit to stop.")
print("=" * 35)

while True:
    try:
        question = input("\nPhi: ").strip()

        if question.lower() in ("exit", "quit", "stop"):
            print("FRANKY AI: Khublei! Sa peit biang.")
            break

        if not question:
            continue

        elapsed = time.monotonic() - last_request

        if last_request and elapsed < WAIT_SECONDS:
            wait = WAIT_SECONDS - elapsed
            print(f"\nAp {wait:.0f} second...")
            time.sleep(wait)

        history.append("User: " + question)
        prompt = SYSTEM + "\n\n" + "\n".join(history[-12:])

        print("\nFRANKY AI: Nga dang pyrkhat...")

        last_request = time.monotonic()

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )

        answer = response.text or "Ym shym la ioh jubab."

        print("\nFRANKY AI:", answer)
        history.append("FRANKY AI: " + answer)

    except KeyboardInterrupt:
        print("\nLa pynkut.")
        break

    except Exception as error:
        message = str(error)

        if "429" in message or "RESOURCE_EXHAUSTED" in message:
            print("\nFRANKY AI: Ka API quota ka la poi sha u pud.")
            print("Peit ïa: https://aistudio.google.com/rate-limit")
        else:
            print("\nERROR:", message)


