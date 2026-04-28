import json
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def parse_jd(jd_text):

    prompt = f"""
You are a strict JSON generator.

Extract from job description:
- skills (list)
- experience (number)
- role (string)

RULES:
- Return ONLY valid JSON
- No explanation
- No text before or after JSON

Job Description:
{jd_text}

Format:
{{
  "skills": ["Python"],
  "experience": 2,
  "role": "Python Developer"
}}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    content = res.choices[0].message.content.strip()

    # 🔥 SAFE PARSING (VERY IMPORTANT)
    try:
        # extract JSON part only
        start = content.find("{")
        end = content.rfind("}") + 1
        clean_json = content[start:end]

        return json.loads(clean_json)

    except Exception as e:
        print("JD PARSE ERROR:", e)
        print("RAW RESPONSE:", content)

        # fallback (NEVER crash app)
        return {
            "skills": [],
            "experience": 0,
            "role": "Unknown"
        }