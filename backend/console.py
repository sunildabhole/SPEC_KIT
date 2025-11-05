import requests
import argparse

def main():
    parser = argparse.ArgumentParser(description='CLI to test the AI Resume Skill Matcher API.')
    parser.add_argument('resumes', type=str, nargs='+', help='Paths to the resume files.')
    parser.add_argument('job_description', type=str, help='Path to the job description file.')
    args = parser.parse_args()

    with open(args.job_description, 'r') as f:
        job_description_text = f.read()

    files = []
    for resume_path in args.resumes:
        files.append(('resumes', (resume_path, open(resume_path, 'rb'))))

    data = {'job_description': job_description_text}
    response = requests.post("http://127.0.0.1:8000/match", files=files, data=data)

    print(response.json())

if __name__ == "__main__":
    main()
