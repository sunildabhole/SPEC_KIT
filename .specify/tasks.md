# Tasks: AI Resume Skill Matcher

**Input**: Design documents from this directory.

## Phase 1: Setup & Core Models

- [ ] T001 Create project structure (`backend`, `frontend` directories).
- [ ] T002 Initialize Python project with dependencies (`FastAPI`, `spaCy`, `pandas`, etc.).
- [ ] T003 [P] Define Pydantic models in `backend/src/models/` for API requests and responses (e.g., `JobDescription`, `Resume`, `MatchResult`).

---

## Phase 2: User Story 1 - Core Skill Analysis (P1)

**Goal**: Analyze a single resume against a single job description.

### Tests for User Story 1

- [x] T004 [US1] Write unit tests for resume parsing (PDF and DOCX).
- [x] T005 [US1] Write unit tests for the skill extraction service.
- [x] T006 [US1] Write an integration test for the main analysis endpoint.

### Implementation for User Story 1

- [x] T007 [P] [US1] Implement resume text extraction service in `backend/src/services/parsing.py` for PDF and DOCX files.
- [x] T008 [P] [US1] Implement skill extraction service in `backend/src/services/nlp.py` using spaCy.
- [x] T009 [US1] Implement scoring service in `backend/src/services/scoring.py`.
- [x] T010 [US1] Create the main analysis endpoint in `backend/src/api/matcher.py` that ties the services together.
- [x] T011 [US1] Build a basic console script to interact with the API endpoint.

---

## Phase 3: User Story 2 - Batch Resume Analysis (P2)

**Goal**: Analyze multiple resumes against a single job description.

### Implementation for User Story 2

- [x] T012 [US2] Update the API endpoint in `backend/src/api/matcher.py` to accept multiple resume files.
- [x] T013 [US2] Modify the scoring service to process a batch of resumes and return a ranked list.
- [x] T014 [US2] Update the console script to support uploading multiple resumes.

---

## Phase 4: User Story 3 - Simple Web Interface (P3)

**Goal**: Provide a user-friendly web interface for the tool.

- [x] T015 [US3] Set up a simple frontend project (e.g., using Streamlit or basic HTML/JS).
- [x] T016 [US3] Create a file upload component for the resume(s) and a text area for the job description.
- [x] T017 [US3] Implement the logic to call the backend API and display the results in a clear, readable format.
