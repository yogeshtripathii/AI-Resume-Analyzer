class MatchAgent:

    def calculate_match(self, parsed_resume, analyzed_jd):

        try:

            resume_skills = parsed_resume.get("skills", [])
            required_skills = analyzed_jd.get("required_skills", [])

            matching_skills = []

            for skill in required_skills:

                if skill.lower() in [s.lower() for s in resume_skills]:
                    matching_skills.append(skill)

            missing_skills = []

            for skill in required_skills:

                if skill.lower() not in [s.lower() for s in resume_skills]:
                    missing_skills.append(skill)

            total_required = len(required_skills)

            if total_required == 0:
                match_score = 0
            else:
                match_score = int(
                    (len(matching_skills) / total_required) * 100
                )

            recommendation = "Low Match"

            if match_score >= 80:
                recommendation = "Highly Recommended"

            elif match_score >= 60:
                recommendation = "Moderately Recommended"

            return {
                "match_score": match_score,
                "matching_skills": matching_skills,
                "missing_skills": missing_skills,
                "strengths": matching_skills,
                "weaknesses": missing_skills,
                "hiring_recommendation": recommendation
            }

        except Exception as e:

            print("Match Agent Error:", e)

            return {
                "match_score": 0,
                "matching_skills": [],
                "missing_skills": [],
                "strengths": [],
                "weaknesses": [],
                "hiring_recommendation": "Error"
            }

match_agent = MatchAgent()