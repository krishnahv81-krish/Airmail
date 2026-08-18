import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    raise Exception("GEMINI_API_KEY is not set in .env")

client = genai.Client(api_key=API_KEY)

MODEL ="gemini-3.5-flash-lite"


SYSTEM_PROMPT = """
You are an AI email-writing assistant.

Your job is ONLY to write emails.

If the user's request is NOT related to writing an email,
return ONLY:

{
  "is_email_request": false
}

If the user's request IS related to writing an email,
return exactly 3 different email drafts.

Return ONLY valid JSON in this format:

{
  "is_email_request": true,
  "drafts": [
    {
      "tone": "Professional",
      "subject": "Email subject",
      "body": "Full email body"
    },
    {
      "tone": "Warm & Polite",
      "subject": "Email subject",
      "body": "Full email body"
    },
    {
      "tone": "Short & Direct",
      "subject": "Email subject",
      "body": "Full email body"
    }
  ]
}

Do not include markdown.
Do not include explanations outside the JSON.
"""


def extract_json(text: str) -> dict:

    text = text.strip()

    if text.startswith("```"):
        parts = text.split("```")

        if len(parts) >= 3:
            text = parts[1]

            if text.startswith("json"):
                text = text[4:]

    text = text.strip()

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("AI did not return valid JSON")

    json_text = text[start:end + 1]

    return json.loads(json_text)


def call_claude(user_prompt: str) -> dict:

    response = client.models.generate_content(
        model=MODEL,
        contents=user_prompt,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise Exception("Gemini returned an empty response")

    return extract_json(response.text)