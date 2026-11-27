import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def calculate_match_score(resume_text, jd_text):
    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(jd_text)

    if not cleaned_resume or not cleaned_jd:
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([cleaned_resume, cleaned_jd])
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    tfidf_score = similarity * 100

    matched, missing = analyze_skill_gap(resume_text, jd_text)
    total_jd_skills = len(matched) + len(missing)

    if total_jd_skills > 0:
        skill_score = (len(matched) / total_jd_skills) * 100
        final_score = (0.7 * skill_score) + (0.3 * tfidf_score)
    else:
        final_score = tfidf_score

    return round(final_score, 2)


SKILLS_DB = [
    "python", "java", "c", "c++", "c#", "go", "rust", "javascript", "typescript",
    "php", "ruby", "swift", "kotlin", "scala", "bash", "matlab", "sql",
    "html", "css", "react", "angular", "vue", "next.js", "node.js", "express",
    "flask", "django", "fastapi", "spring boot", "streamlit", "flutter",
    "react native", "android", "ios", "graphql", "rest api",
    "postgresql", "mysql", "mongodb", "sqlite", "redis", "oracle", "firebase",
    "elasticsearch", "dynamodb", "cassandra",
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible",
    "jenkins", "ci/cd", "github actions", "linux", "git", "github",
    "kafka", "spark", "airflow", "hadoop", "snowflake", "databricks",
    "microservices", "system design",
    "machine learning", "deep learning", "nlp", "computer vision",
    "scikit-learn", "pandas", "numpy", "tensorflow", "pytorch", "spacy", "nltk",
    "power bi", "tableau", "excel", "data analysis", "data visualization",
    "statistics", "llm", "generative ai",
    "data structures", "algorithms", "oop", "dbms", "operating systems",
    "computer networks", "unit testing", "pytest", "selenium", "cybersecurity",
    "ui/ux", "figma", "photoshop", "illustrator", "canva", "wireframing",
    "prototyping", "product management", "agile", "scrum", "jira",
    "financial analysis", "accounting", "bookkeeping", "budgeting", "forecasting",
    "tally", "sap", "auditing", "taxation", "risk management", "corporate finance",
    "digital marketing", "seo", "sem", "content writing", "copywriting",
    "social media marketing", "google analytics", "email marketing",
    "lead generation", "sales", "crm", "salesforce", "hubspot",
    "market research", "branding", "public relations",
    "human resources", "recruitment", "talent acquisition", "payroll",
    "onboarding", "employee relations", "supply chain", "logistics",
    "inventory management", "procurement", "operations management",
    "project management", "stakeholder management", "business analysis",
    "customer service", "client management",
    "communication", "leadership", "teamwork", "problem solving",
    "critical thinking", "time management", "adaptability", "analytical thinking",
    "presentation", "negotiation", "decision making", "conflict resolution",
    "attention to detail", "multitasking", "collaboration", "strategic planning",
    "mentoring", "public speaking"
]


def extract_skills(text):
    text_lower = text.lower()
    found_skills = set()
    for skill in SKILLS_DB:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, text_lower):
            found_skills.add(skill)
    return found_skills


def analyze_skill_gap(resume_text, jd_text):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = sorted(resume_skills.intersection(jd_skills))
    missing = sorted(jd_skills.difference(resume_skills))

    return matched, missing