import streamlit as st
import requests

st.title("AI Resume Skill Matcher")

job_description = st.text_area("Job Description")

uploaded_files = st.file_uploader("Choose resume files", accept_multiple_files=True)

if st.button("Analyze"):
    if uploaded_files and job_description:
        files = []
        for uploaded_file in uploaded_files:
            files.append(("resumes", (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)))
        
        data = {"job_description": job_description}
        response = requests.post("http://127.0.0.1:8000/match", files=files, data=data)
        
        st.write(response.json())
    else:
        st.write("Please provide a job description and at least one resume.")
