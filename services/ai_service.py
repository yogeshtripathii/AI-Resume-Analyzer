import os
import time
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


print(os.getenv("GEMINI_API_KEY"))

class GeminiService:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY missing in .env")

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def get_json_response(self, prompt):

        try:

            time.sleep(5)

            response = self.model.generate_content(prompt)

            text_response = response.text.strip()

            text_response = text_response.replace("```json", "")
            text_response = text_response.replace("```", "")
            text_response = text_response.strip()

            start = text_response.find("{")
            end = text_response.rfind("}") + 1

            if start != -1 and end != -1:
                text_response = text_response[start:end]

            return text_response

        except Exception as e:

            print("Gemini Error:", e)

            return None

gemini_service = GeminiService()