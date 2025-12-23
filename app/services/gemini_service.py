import google.generativeai as genai
from app.core.config import get_settings
import json
import re

settings = get_settings()

class GeminiService:
    def __init__(self):
        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel('gemini-flash-latest')

    async def extract_fields(self, text: str) -> dict:
        prompt = f"""
        Extract the following fields from the contract text below. Return ONLY a JSON object.
        Fields:
        - parties (list of names)
        - effective_date (string)
        - term (string)
        - governing_law (string)
        - payment_terms (string)
        - termination (string)
        - auto_renewal (boolean)
        - confidentiality (string)
        - indemnity (string)
        - liability_cap (number + currency if available)
        - signatories (list of dicts with name, title)

        Contract Text:
        {text[:10000]} # Limit text for prompt
        """
        
        response = self.model.generate_content(prompt)
        return self._parse_json(response.text)

    async def audit_contract(self, text: str) -> list:
        prompt = f"""
        Audit this contract for risky clauses. Focus on:
        1. Auto-renewal with less than 30 days notice.
        2. Unlimited liability.
        3. Broad indemnity.
        4. Unusual termination rights.

        Return a JSON list of findings. Each finding should have:
        - severity (High, Medium, Low)
        - finding (Description)
        - evidence (Short snippet from text)
        - recommendation (Correction)

        Contract Text:
        {text[:10000]}
        """
        
        response = self.model.generate_content(prompt)
        return self._parse_json(response.text)

    def _parse_json(self, response_text: str):
        try:
            # Clean possible markdown code blocks
            clean_text = re.sub(r'```json\n?|\n?```', '', response_text).strip()
            return json.loads(clean_text)
        except Exception as e:
            print(f"JSON Parsing Error: {e}\nRaw Response: {response_text}")
            return {"error": "Failed to parse JSON response from AI", "raw": response_text}

gemini_service = GeminiService()
