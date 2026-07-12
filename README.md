# RecruitAI 🤖

An AI-powered Resume Screening System built with Python and FastAPI.

## Features

- Upload PDF resumes
- Extract text from PDF resumes
- Resume parsing (Coming Soon)
- AI skill extraction (Coming Soon)
- Candidate ranking (Coming Soon)

## Tech Stack

- Python
- FastAPI
- PyMuPDF
- Git
- GitHub

## Project Structure

```
RecruitAI/
│
├── app/
│   ├── main.py
│   ├── pdf_reader.py
│   └── __init__.py
│
├── resumes/
├── README.md
└── requirements.txt
```

## Run the Project

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open:

http://127.0.0.1:8000/docs