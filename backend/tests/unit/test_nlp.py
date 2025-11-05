import pytest
from backend.src.services.nlp import extract_skills

def test_extract_skills():
    text = "The candidate should have experience in Python, JavaScript, and Project Management."
    expected_skills = ["Python", "JavaScript", "Project Management"]
    assert set(extract_skills(text)) == set(expected_skills)
