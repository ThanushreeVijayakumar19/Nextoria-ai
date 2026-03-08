
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

STOP_WORDS = set(stopwords.words('english'))


def preprocess_text(text):
    """Clean and normalize text."""
    text = text.lower()
    text = re.sub(r'\n+', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9\s\+\#]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def extract_skills_from_text(text, skill_list):
    """Extract skills from text by matching against a skill list."""
    text = preprocess_text(text)
    found_skills = []
    for skill in skill_list:
        skill_lower = skill.lower()
        pattern = r'\b' + re.escape(skill_lower) + r'\b'
        if re.search(pattern, text):
            found_skills.append(skill)
    return found_skills


def calculate_match_score(resume_text, required_skills):
    """Calculate TF-IDF cosine similarity match score."""
    required_text = ' '.join(required_skills)
    resume_clean = preprocess_text(resume_text)

    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform([resume_clean, required_text])
        score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return round(score * 100, 2)
    except Exception:
        return 0.0


def get_skill_gap(resume_skills, required_skills):
    """Identify missing skills."""
    resume_skills_lower = [s.lower() for s in resume_skills]
    missing = [s for s in required_skills if s.lower() not in resume_skills_lower]
    return missing