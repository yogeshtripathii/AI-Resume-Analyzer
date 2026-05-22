import json
from services.ai_service import gemini_service

class JobDescriptionAgent:

    def analyze(self, jd_text):

        prompt = f"""
        Analyze this job description.

        Return ONLY valid JSON.

        {{
            "required_skills": [],
            "preferred_skills": [],
            "experience_requirements": "",
            "education_requirements": "",
            "keywords": [],
            "role_summary": ""
        }}

        Job Description:
        {jd_text}
        """

        try:

            response = gemini_service.get_json_response(prompt)

            return json.loads(response)

        except Exception as e:

            print("Job Agent Error:", e)

            return {
                "required_skills": [],
                "preferred_skills": [],
                "experience_requirements": "",
                "education_requirements": "",
                "keywords": [],
                "role_summary": ""
            }

job_agent = JobDescriptionAgent()