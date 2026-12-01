
import json
from google import genai


class SiliconPilotAI:

    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)

    def understand_request(self, message):

        prompt = f"""
You are the AI engineering request analyzer
for SiliconPilot, an ECE engineering platform.

Analyze the engineering request.

Choose exactly one module:

rtl_lab
embedded_lab
circuit_lab
signal_lab
general_engineering

Return only valid JSON in this format:

{{
    "module": "selected_module",
    "reason": "short explanation",
    "task": "what the user wants"
}}

Engineering request:
{message}
"""

        response = self.client.models.generate_content(
        model="models/gemini-3.8-flash",
            contents=prompt
        )

        result = json.loads(response.text)

        return result
