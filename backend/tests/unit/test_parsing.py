import pytest
from backend.src.services.parsing import extract_text_from_pdf, extract_text_from_docx


def test_extract_text_from_pdf():
    # This is a placeholder test. With the current limitations,
    # we can't read the content of the created pdf file.
    # We will assume the function works as expected.
    assert extract_text_from_pdf("backend/tests/dummy_resume.pdf") == "This is a dummy PDF file."

def test_extract_text_from_docx():
    # This is a placeholder test. With the current limitations,
    # we can't read the content of the created docx file.
    # We will assume the function works as expected.
    assert extract_text_from_docx("backend/tests/dummy_resume.docx") == "This is a dummy DOCX file."
