import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI()

def simulate_interest(candidate, role):
    prompt = f"""
    You are {candidate['name']}.
    Are you interested in {role} job?

    Give response and interest score (0-100).
    Return JSON:
    {{
        "interest_score": number
    }}
    """

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return json.loads(res.choices[0].message.content)["interest_score"]