import os
import json
from google import genai
from dotenv import load_dotenv

# .env is in the backend/ directory (two levels up from this file)
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env'))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY").strip('"')
)

def analyze_insurance_lead(content: str):

    prompt = f"""
You are an insurance lead qualification engine.

Analyze the lead text below.

Lead Text:
{content}

Return ONLY valid JSON in this format:

{{
    "insurance_type": "",
    "score": 0,
    "ai_summary": ""
}}

Rules:
- Health insurance -> score 70-100
- Term insurance -> score 70-100
- Casual discussion -> score below 40
- Recommendation request -> add 20 points
- Parents insurance -> add 10 points
- Family insurance -> add 10 points
- Immediate purchase intent -> add 20 points
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    cleaned = response.text.replace("```json", "").replace("```", "")

    return json.loads(cleaned)