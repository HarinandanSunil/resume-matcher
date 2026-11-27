# Resume & Job Description Matcher (Mini ATS)

**Live Demo:** [Try the Resume Matcher](https://harinandan-resume-matcher.streamlit.app)


![Resume Matcher Demo](demo.png)

A web application that evaluates how well a PDF resume matches a job description using NLP and a weighted hybrid scoring model.

## Features
- **PDF Text Extraction:** Parses text from uploaded PDF resumes using `pypdf`.
- **Hybrid Match Scoring:** Combines **70% Skill Overlap** and **30% TF-IDF Cosine Similarity** for realistic ATS-style scoring.
- **Skill Gap Analysis:** Identifies matched and missing skills across tech and non-tech domains using regex word-boundary matching.

## Tech Stack
- **Language:** Python
- **Frontend:** Streamlit
- **NLP / ML:** scikit-learn (TF-IDF Vectorizer, Cosine Similarity)
- **PDF Parsing:** pypdf

