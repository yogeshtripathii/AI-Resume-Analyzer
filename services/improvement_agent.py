import json
import os
from services.ai_service import gemini_client

class ResumeImprovementAgent:
    """
    An MCP-style agent responsible for generating professional 
    resume improvement suggestions to optimize for ATS and human recruiters.
    """

    def generate_suggestions(self, resume_text):
        """
        Analyzes resume text and provides structured improvements.
        """
        prompt = f"""
        You are an elite Executive Career Coach and ATS Specialist. 
        Perform a deep audit of the following Resume and provide professional improvement suggestions.
        
        RESUME TEXT:
        {resume_text}
        
        Provide your audit strictly in the following JSON format:
        {{
            "weak_sections": [
                {{"section": "Section Name", "issue": "Description of the problem", "fix": "Specific advice to improve it"}}
            ],
            "ats_keyword_optimization": [
                {{"category": "Category (e.g., Tech Stack, Soft Skills)", "suggestions": ["Keyword1", "Keyword2"]}}
            ],
            "action_verb_upgrades": [
                {{"old_phrase": "e.g., Worked on", "better_verb": "e.g., Orchestrated", "reason": "Why it is stronger"}}
            ],
            "project_refinement": [
                {{"project_name": "Name", "advice": "How to make the impact more measurable using metrics (e.g., STAR/XYZ method)"}}
            ],
            "formatting_and_layout": [
                "Suggestion 1 (e.g., font, spacing, section order)"
            ],
            "professional_summary_revisions": "A rewritten, high-impact version of their professional summary/objective"
        }}
        
        Focus on:
        - Quantifiable achievements (use numbers, %, $)
        - Industry-standard terminology
        - Removing redundant filler words
        - Readability for both AI (ATS) and human eyes
        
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
            print(f"Improvement Agent Error: {e}")
            return {
                "error": "Failed to generate improvements",
                "details": str(e)
            }

# Reusable instance
improvement_agent = ResumeImprovementAgent()
