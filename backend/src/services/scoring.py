def calculate_score(resume_skills: list[str], job_skills: list[str]) -> dict:
    matched_skills = list(set(resume_skills) & set(job_skills))
    unmatched_skills = list(set(job_skills) - set(resume_skills))
    
    if not job_skills:
        score = 0.0
    else:
        score = len(matched_skills) / len(job_skills)
        
    return {
        "score": score,
        "matched_skills": matched_skills,
        "unmatched_skills": unmatched_skills
    }