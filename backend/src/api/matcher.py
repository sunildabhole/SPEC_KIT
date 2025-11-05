from fastapi import APIRouter, UploadFile, File, Form
from typing import List
from backend.src.services.parsing import extract_text_from_pdf, extract_text_from_docx
from backend.src.services.nlp import extract_skills
from backend.src.services.scoring import calculate_score
from backend.src.models.matcher_models import MatchResult

router = APIRouter()

@router.post("/match", response_model=List[MatchResult])
async def match_resume_to_job(resumes: List[UploadFile] = File(...), job_description: str = Form(...)):
    job_skills = extract_skills(job_description)
    results = []

    for resume in resumes:
        if resume.filename.endswith('.pdf'):
            resume_text = extract_text_from_pdf(resume.file)
        elif resume.filename.endswith('.docx'):
            resume_text = extract_text_from_docx(resume.file)
        else:
            # Skip unsupported files
            continue

        resume_skills = extract_skills(resume_text)
        result = calculate_score(resume_skills, job_skills)

        results.append(MatchResult(
            resume_file_name=resume.filename,
            score=result["score"],
            matched_skills=result["matched_skills"],
            unmatched_skills=result["unmatched_skills"]
        ))
    
    # Sort results by score in descending order
    results.sort(key=lambda x: x.score, reverse=True)
    
    return results
