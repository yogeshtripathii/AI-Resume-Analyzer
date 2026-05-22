import json
import os
from services.ai_service import gemini_client

class ResumeSummaryAgent:
    """
    An MCP-style agent responsible for generating professional branding 
    content based on resume experience.
    """

    def generate_branding(self, resume_text):
        """
        Generates a professional summary, career objective, and skills overview.
        """
        prompt = f"""
        You are an expert Resume Writer and Branding Specialist. 
        Analyze the following Resume content and generate professional branding statements.
        
        RESUME CONTENT:
        {resume_text}
        
        Provide the response strictly in the following JSON format:
        {{
            "professional_summary": "A 3-4 sentence high-impact summary focusing on experience and value proposition.",
            "career_objective": "A 1-2 sentence statement focusing on career goals and alignment with potential roles.",
            "skills_overview": {{
                "technical_skills": ["Skill1", "Skill2"],
                "soft_skills": ["Skill1", "Skill2"],
                "tools_and_technologies": ["Tool1", "Tool2"]
            }},
            "branding_punchline": "A single powerful sentence that sums up the candidate's professional identity."
        }}
        
        Guidelines:
        - Use strong action verbs.
        - Focus on results and achievements.
        - Ensure the tone is professional and confident.
        - Categorize skills logically.
        
        Ensure the JSON is valid and only return the JSON object.
        """
        
        try:
            response_text = gemini_client.get_response(prompt)
            
            # Clean Markdown if present
            if response_text.startswith("```json"):
                response_text = response_text[7:-3].strip()
            elif response_text.startswith("```"):
                response_text = response_text[3:-3].strip()
                
            return json.loads(response_text)
        except Exception as e:
            print(f"Summary Agent Error: {e}")
            return {
                "error": "Failed to generate professional branding",
                "details": str(e)
            }

# Reusable instance
summary_agent = ResumeSummaryAgent()
