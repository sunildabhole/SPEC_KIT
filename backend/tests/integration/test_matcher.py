from fastapi.testclient import TestClient
from backend.src.main import app

client = TestClient(app)

def test_match_resume_to_job():
    # This is a placeholder for the integration test.
    # We will implement this after implementing the endpoint.
    response = client.post("/match", json={
        "resume_text": "Experience with Python and JavaScript",
        "job_description_text": "We are looking for a developer with Python skills."
    })
    assert response.status_code == 200
    data = response.json()
    assert "score" in data
    assert data["score"] > 0
