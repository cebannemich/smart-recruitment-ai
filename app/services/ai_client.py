import requests
import json
import re

def call_ai(prompt: str, system: str, api_key: str):

    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    # sécurité
    if "choices" not in result:
        return {"error": result}

    content = result["choices"][0]["message"]["content"]
    cleaned = clean_json_response(content)

    try:
        return json.loads(cleaned)
    except:
        return {
            "error": "invalid_json",
            "raw": content,
            "cleaned": cleaned
        }

def clean_json_response(content: str):
    content = re.sub(r"```json", "", content)
    content = re.sub(r"```", "", content)
    return content.strip()

