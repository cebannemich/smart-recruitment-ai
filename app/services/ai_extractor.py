import json
import requests

def extract_with_ai(text: str, api_key: str):

    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Extract structured data from this CV.

Return ONLY valid JSON with:
- nom
- prenom
- email
- telephone
- pays
- skills (array)
- resume (2-3 sentences professional summary)
- experience (list of jobs with poste, entreprise, durée)
- education (degree, school)
- languages (array)
- seniority (Junior/Mid/Senior)
- domain (main profession area)
- score (0-100 candidate quality)

CV TEXT:
{text}
"""

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are a CV data extraction assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    response = requests.post(url, headers=headers, json=payload)

    result = response.json()

    content = result["choices"][0]["message"]["content"]

    try:
        return json.loads(content)
    except:
        return {
            "error": "invalid_json",
            "raw": content
        }