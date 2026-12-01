import pymupdf as fitz
import re

from ai.skill_gap import CAREER_SKILLS


# Skills database
SKILL_DATABASE = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Flask",
    "Django",
    "SQL",
    "MySQL",
    "SQLite",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Excel",
    "Power BI",
    "Tableau",
    "Statistics",
    "Data Visualization",
    "Git",
    "GitHub",
    "Linux",
    "Networking",
    "Cybersecurity",
    "Ethical Hacking",
    "AWS",
    "Azure",
    "Cloud Computing",
    "Docker",
    "Kubernetes",
    "Communication",
    "Problem Solving",
    "Data Structures",
    "Algorithms",
    "OOP",
    "REST API",
    "MongoDB",
    "PostgreSQL",
    "PHP",
    "Node.js",
    "Angular",
    "Vue.js",
    "CI/CD"
]


def extract_resume_text(pdf_path):

    text = ""

    try:

        document = fitz.open(pdf_path)

        for page in document:

            text += page.get_text() + "\n"

        document.close()

    except Exception as e:

        raise ValueError("Unable to read this PDF resume.") from e

    return text


def extract_skills(text):

    detected_skills = []

    text_lower = text.lower()

    for skill in SKILL_DATABASE:

        skill_lower = skill.lower()

        # Special handling for short skill names
        if skill_lower in ["c++", "c#"]:

            if skill_lower in text_lower:
                detected_skills.append(skill)

        else:

            pattern = r"\b" + re.escape(skill_lower) + r"\b"

            if re.search(pattern, text_lower):

                detected_skills.append(skill)

    return detected_skills


def calculate_ats_score(text, detected_skills):

    score = 0

    # Resume length
    if len(text) > 500:
        score += 20

    if len(text) > 1000:
        score += 10

    # Skills
    if len(detected_skills) >= 3:
        score += 20

    if len(detected_skills) >= 6:
        score += 10

    # Section keywords
    sections = [
        "education",
        "experience",
        "project",
        "skills",
        "objective",
        "certification"
    ]

    found_sections = sum(
        1 for section in sections
        if section in text.lower()
    )

    score += min(found_sections * 5, 30)

    # Email detection
    if re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    ):
        score += 5

    # Phone detection
    if re.search(r"\b\d{10}\b", text):
        score += 5

    return min(score, 100)


def analyze_resume(pdf_path, target_career=None):

    text = extract_resume_text(pdf_path)

    detected_skills = extract_skills(text)

    ats_score = calculate_ats_score(
        text,
        detected_skills
    )

    required_skills = []

    missing_skills = []

    skill_match_percentage = 0

    if target_career in CAREER_SKILLS:

        required_skills = CAREER_SKILLS[target_career]

        detected_lower = [
            skill.lower()
            for skill in detected_skills
        ]

        required_lower = [
            skill.lower()
            for skill in required_skills
        ]

        matched_skills = [
            skill
            for skill in required_skills
            if skill.lower() in detected_lower
        ]

        missing_skills = [
            skill
            for skill in required_skills
            if skill.lower() not in detected_lower
        ]

        if required_skills:

            skill_match_percentage = round(
                len(matched_skills) / len(required_skills) * 100
            )

    suggestions = []

    if len(detected_skills) < 5:

        suggestions.append(
            "Add more relevant technical skills to your resume."
        )

    if "project" not in text.lower():

        suggestions.append(
            "Add a Projects section with your academic and practical projects."
        )

    if "education" not in text.lower():

        suggestions.append(
            "Add a clear Education section."
        )

    if "experience" not in text.lower():

        suggestions.append(
            "Include internships, practical experience or project experience."
        )

    if "certification" not in text.lower():

        suggestions.append(
            "Add relevant certifications to strengthen your resume."
        )

    if ats_score < 60:

        suggestions.append(
            "Improve resume formatting and include relevant job keywords."
        )

    if missing_skills:

        suggestions.append(
            "Develop the missing skills required for your target career."
        )

    return {
        "ats_score": ats_score,
        "detected_skills": detected_skills,
        "required_skills": required_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": skill_match_percentage,
        "suggestions": suggestions,
        "resume_text": text
    }