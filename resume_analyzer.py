import re
import fitz


SKILLS_DATABASE = [
    "Python", "Java", "C", "C++", "C#", "JavaScript",
    "HTML", "CSS", "React", "Node.js", "Flask", "Django",
    "SQL", "MySQL", "SQLite", "MongoDB",
    "Machine Learning", "Deep Learning", "Artificial Intelligence",
    "Data Science", "Data Analysis", "Pandas", "NumPy",
    "TensorFlow", "PyTorch", "Scikit-learn",
    "Git", "GitHub", "Docker", "AWS", "Azure",
    "Communication", "Leadership", "Problem Solving",
    "Teamwork", "Project Management",
    "Excel", "Power BI", "Tableau",
    "REST API", "API", "Linux", "Networking"
]


def extract_text_from_pdf(file_path):

    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


def analyze_resume(file_path):

    text = extract_text_from_pdf(file_path)

    if not text.strip():
        return {
            "score": 0,
            "skills": [],
            "missing_skills": SKILLS_DATABASE[:10],
            "suggestions": [
                "Unable to extract text from this PDF.",
                "Upload a text-based PDF resume."
            ],
            "resume_text": ""
        }

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS_DATABASE:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    missing_skills = [
        skill for skill in SKILLS_DATABASE
        if skill not in found_skills
    ]

    score = 0

    # Resume length
    if len(text.split()) >= 100:
        score += 20

    # Skills
    score += min(len(found_skills) * 3, 30)

    # Education
    if any(word in text_lower for word in
           ["education", "degree", "university", "college"]):
        score += 10

    # Experience
    if any(word in text_lower for word in
           ["experience", "internship", "work experience"]):
        score += 10

    # Projects
    if "project" in text_lower or "projects" in text_lower:
        score += 10

    # Contact details
    if re.search(r'\b[\w.-]+@[\w.-]+\.\w+\b', text):
        score += 5

    if re.search(r'\b\d{10}\b', text):
        score += 5

    # Formatting sections
    if any(word in text_lower for word in
           ["summary", "objective", "profile"]):
        score += 5

    if any(word in text_lower for word in
           ["certification", "certifications"]):
        score += 5

    score = min(score, 100)

    suggestions = []

    if len(text.split()) < 100:
        suggestions.append(
            "Add more detailed information to your resume."
        )

    if len(found_skills) < 5:
        suggestions.append(
            "Add more technical and professional skills."
        )

    if "project" not in text_lower:
        suggestions.append(
            "Add projects to demonstrate your practical knowledge."
        )

    if "experience" not in text_lower:
        suggestions.append(
            "Add internship, training, or work experience."
        )

    if not re.search(r'\b[\w.-]+@[\w.-]+\.\w+\b', text):
        suggestions.append(
            "Add a valid email address."
        )

    if not any(word in text_lower for word in
               ["education", "degree", "university", "college"]):
        suggestions.append(
            "Add your education details."
        )

    if not suggestions:
        suggestions.append(
            "Your resume looks good. Keep improving your projects and skills."
        )

    return {
        "score": score,
        "skills": found_skills,
        "missing_skills": missing_skills[:10],
        "suggestions": suggestions,
        "resume_text": text
    }