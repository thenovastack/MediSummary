import os
import json
from google import genai
from dotenv import load_dotenv
from prompts.medical_prompt import MEDICAL_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_report(report_text):

    prompt = MEDICAL_PROMPT + report_text

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    # Remove markdown fences if Gemini adds them
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)