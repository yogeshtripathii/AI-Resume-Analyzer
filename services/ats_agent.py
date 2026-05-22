import json
import os
from services.ai_service import gemini_client

class ATSOptimizationAgent:
    """
    An MCP-style agent responsible for analyzing resume compatibility 
    with Applicant Tracking Systems (ATS).
    """

    def analyze_compatibility(self, resume_text):
        """
        Analyzes the resume text for ATS compatibility and suggests optimizations.
        """
        prompt = f"""
        You are a Senior ATS Architect and Technical Recruiter. 
        Analyze the following Resume for ATS compatibility and parsing efficiency.
        
        RESUME TEXT:
        {resume_text}
        
        Provide a technical analysis strictly in the following JSON format:
        {{
            "ats_compatibility_score": 0-100,
            "parsing_issues": [
                {{"issue": "Technical issue (e.g., non-standard font, complex layout)", "severity": "High/Medium/Low", "fix": "How to fix for better parsing"}}
            ],
            "missing_critical_keywords": [
                {{"keyword": "Keyword", "importance": "Why this is critical for your industry"}}
            ],
            "description_strength_audit": [
                {{"original": "Original bullet point", "critique": "Why it is weak for ATS", "optimized": "ATS-friendly version"}}
            ],
            "optimization_tips": [
                "Tip 1 (e.g., Save as PDF with standard encoding)",
                "Tip 2 (e.g., Use standard section headers like 'Work Experience')"
            ],
            "overall_ats_verdict": "A brief technical summary of how well an ATS would rank this resume."
        }}
        
        Focus on:
        - Section header standardization
        - Keyword density and placement
        - Technical parseability (avoiding elements that break parsers)
        - Bullet point impact and structure
        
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
            print(f"ATS Agent Error: {e}")
            return {
                "error": "Failed to perform ATS optimization analysis",
                "details": str(e)
            }

# Reusable instance
ats_agent = ATSOptimizationAgent()
