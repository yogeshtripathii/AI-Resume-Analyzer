from services.parser_agent import parser_agent
from services.job_agent import job_agent
from services.match_agent import match_agent

def perform_full_analysis(resume_text, job_description):

    try:

        parsed_resume = parser_agent.parse(resume_text)

        analyzed_jd = job_agent.analyze(job_description)

        match_data = match_agent.calculate_match(
            parsed_resume,
            analyzed_jd
        )

        full_report = {
            "parsed_resume": parsed_resume,
            "job_analysis": analyzed_jd,
            "match_analysis": match_data
        }

        return full_report

    except Exception as e:

        print("Orchestration Error:", e)

        return {
            "error": str(e)
        }