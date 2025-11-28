import os
import json
import re
import google.generativeai as genai

class GeminiModel:
    def __init__(self):
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel("models/gemini-2.0-flash")

    def process_command(self, user_text, system_state):
        prompt = f"""
Respond ONLY in valid JSON. No markdown. No explanations.

SYSTEM STATE:
{json.dumps(system_state)}

USER MESSAGE:
"{user_text}"

JSON FORMAT:
{{
  "reply": "natural human reply",
  "action": "open_app | close_app | volume | brightness | scroll | type_text | whatsapp_message | none",
  "value": string or number or null
}}
"""

        response = self.model.generate_content(prompt)
        text = response.text.strip()

        # ✅ Remove ```json ``` wrappers if present
        text = re.sub(r"^```json|```$", "", text).strip()

        try:
            data = json.loads(text)
        except Exception:
            return {
                "reply": "Hmm… try that again.",
                "action": "none",
                "value": None
            }

        return {
            "reply": data.get("reply", ""),
            "action": data.get("action", "none"),
            "value": data.get("value")
        }
