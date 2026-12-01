# AI Career Mentor - Skill Gap Analyzer

CAREER_SKILLS = {

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Mathematics",
        "SQL",
        "TensorFlow"
    ],

    "Machine Learning Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Scikit-learn",
        "TensorFlow"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Statistics",
        "Machine Learning",
        "Data Analysis",
        "Data Visualization"
    ],

    "Data Analyst": [
        "SQL",
        "Excel",
        "Python",
        "Data Analysis",
        "Statistics",
        "Power BI"
    ],

    "Software Developer": [
        "Python",
        "Java",
        "Data Structures",
        "Algorithms",
        "SQL",
        "Git"
    ],

    "Software Engineer": [
        "Python",
        "Java",
        "Data Structures",
        "Algorithms",
        "SQL",
        "Git"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "Python",
        "Flask",
        "SQL"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Python",
        "Flask",
        "SQL",
        "Git"
    ],

    "Cybersecurity Analyst": [
        "Networking",
        "Linux",
        "Cybersecurity",
        "Python",
        "Ethical Hacking",
        "Security Tools"
    ],

    "Cloud Engineer": [
        "Linux",
        "Networking",
        "Cloud Computing",
        "AWS",
        "Docker",
        "Python"
    ],

    "DevOps Engineer": [
        "Linux",
        "Git",
        "Docker",
        "Cloud Computing",
        "CI/CD",
        "Python"
    ]
}


def normalize_skill(skill):
    return skill.strip().lower().replace("_", " ")


def analyze_skill_gap(student_skills, target_career):

    # Get required skills
    required_skills = CAREER_SKILLS.get(target_career)

    if required_skills is None:
        return {
            "career": target_career,
            "required_skills": [],
            "existing_skills": [],
            "missing_skills": [],
            "completion_percentage": 0,
            "message": "Career requirements are not available."
        }

    # Normalize student's skills
    student_skills = [
        normalize_skill(skill)
        for skill in student_skills
    ]

    required_normalized = [
        normalize_skill(skill)
        for skill in required_skills
    ]

    # Find existing skills
    existing_skills = []

    for skill in required_skills:
        if normalize_skill(skill) in student_skills:
            existing_skills.append(skill)

    # Find missing skills
    missing_skills = []

    for skill in required_skills:
        if normalize_skill(skill) not in student_skills:
            missing_skills.append(skill)

    # Calculate percentage
    total_skills = len(required_skills)

    if total_skills > 0:
        completion_percentage = round(
            (len(existing_skills) / total_skills) * 100
        )
    else:
        completion_percentage = 0

    return {
        "career": target_career,
        "required_skills": required_skills,
        "existing_skills": existing_skills,
        "missing_skills": missing_skills,
        "completion_percentage": completion_percentage,
        "message": "Analysis completed successfully."
    }