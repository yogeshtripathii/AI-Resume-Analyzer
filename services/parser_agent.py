import json
from services.ai_service import gemini_service

class ResumeParserAgent:

    def parse(self, resume_text):

        prompt = f"""
        Analyze this resume.

        Return ONLY valid JSON.

        {{
            "name": "",
            "email": "",
            "phone": "",
            "skills": [],
            "education": [],
            "experience": [],
            "projects": []
        }}

        Resume:
        {resume_text}
        """

        try:

            response = gemini_service.get_json_response(prompt)

            return json.loads(response)

        except Exception as e:

            print("Parser Agent Error:", e)

            return {
                "name": "",
                "email": "",
                "phone": "",
                "skills": [],
                "education": [],
                "experience": [],
                "projects": []
            }

parser_agent = ResumeParserAgent()