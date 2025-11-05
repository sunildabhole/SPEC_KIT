from pydantic import BaseModel
from typing import List, Optional

class JobDescription(BaseModel):
    text: str

class Resume(BaseModel):
    file_name: str
    content: str

class MatchResult(BaseModel):
    resume_file_name: str
    score: float
    matched_skills: List[str]
    unmatched_skills: List[str]
