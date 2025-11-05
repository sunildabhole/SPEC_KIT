import spacy

# Note: The 'en_core_web_sm' model needs to be downloaded for this to work.
# python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")

# Simple list of skills for demonstration purposes.
# A more robust solution would use a larger, more dynamic list or a trained model.
SKILLS = ["Python", "JavaScript", "Project Management", "FastAPI", "spaCy", "NLTK", "Pandas"]

def extract_skills(text: str) -> list[str]:
    doc = nlp(text)
    found_skills = []
    for token in doc:
        if token.text in SKILLS:
            found_skills.append(token.text)
    return list(set(found_skills)) # Return unique skills

