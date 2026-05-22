import json
import os
from services.ai_service import gemini_client

class SkillGapAgent:
    """
    An MCP-style agent responsible for identifying skill gaps between a resume 
    and a job description and suggesting a learning roadmap.
    """

    def analyze_gap(self, resume_text, job_description):
        """
        Performs a deep comparison and generates a roadmap to bridge the gap.
        """
        prompt = f"""
        You are a Technical Career Mentor and Learning Architect. 
        Compare the candidate's Resume against the Job Description and perform a Skill Gap Analysis.
        
        RESUME:
        {resume_text}
        
        JOB DESCRIPTION:
        {job_description}
        
        Provide the analysis strictly in the following JSON format:
        {{
            "critical_gaps": [
                {{"skill": "Skill Name", "importance": "High/Medium", "reason": "Why this is essential for the role"}}
            ],
            "missing_technologies": ["Tech 1", "Tech 2"],
            "learning_roadmap": [
                {{"step": 1, "topic": "Topic Name", "learning_objective": "What to master", "estimated_time": "e.g., 2 weeks"}}
            ],
            "suggested_certifications": [
                {{"name": "Cert Name", "provider": "e.g., AWS, Coursera", "value": "How it helps for this role"}}
            ],
            "project_ideas": [
                {{"title": "Project Name", "goal": "Build X to demonstrate skill Y", "complexity": "Beginner/Intermediate"}}
            ]
        }}
        
        Ensure the suggestions are realistic and highly relevant to the specific Job Description provided.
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
            print(f"Skill Gap Agent Error: {e}")
            return {
                "error": "Failed to perform skill gap analysis",
                "details": str(e)
            }

# Reusable instance
gap_agent = SkillGapAgent()
