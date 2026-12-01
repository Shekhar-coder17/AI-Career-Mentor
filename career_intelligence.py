import re


CAREER_PROFILES = {
    "Python Developer": {
        "skills": [
            "Python", "SQL", "Git", "Flask", "Django",
            "REST API", "Problem Solving"
        ],
        "salary": "3 - 8 LPA",
        "roadmap": [
            "Master Python programming",
            "Learn OOP and Data Structures",
            "Learn SQL and database management",
            "Build projects using Flask or Django",
            "Learn REST API development",
            "Practice coding interviews"
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python", "SQL", "Data Science", "Machine Learning",
            "Pandas", "NumPy", "Statistics", "Data Analysis",
            "Scikit-learn"
        ],
        "salary": "4 - 12 LPA",
        "roadmap": [
            "Learn Python programming",
            "Learn statistics and probability",
            "Master Pandas and NumPy",
            "Learn data visualization",
            "Study Machine Learning algorithms",
            "Build data science projects"
        ]
    },

    "AI / ML Engineer": {
        "skills": [
            "Python", "Machine Learning", "Deep Learning",
            "Artificial Intelligence", "TensorFlow",
            "PyTorch", "NumPy", "Scikit-learn"
        ],
        "salary": "5 - 15 LPA",
        "roadmap": [
            "Master Python",
            "Learn mathematics for AI",
            "Study Machine Learning",
            "Learn Deep Learning",
            "Explore TensorFlow or PyTorch",
            "Build AI-powered applications",
            "Deploy ML models"
        ]
    },

    "Full Stack Developer": {
        "skills": [
            "HTML", "CSS", "JavaScript", "React",
            "Node.js", "SQL", "MongoDB",
            "REST API", "Git"
        ],
        "salary": "3 - 10 LPA",
        "roadmap": [
            "Learn HTML and CSS",
            "Master JavaScript",
            "Learn React",
            "Learn backend development",
            "Learn SQL and MongoDB",
            "Build full-stack projects",
            "Deploy applications"
        ]
    },

    "Data Analyst": {
        "skills": [
            "SQL", "Excel", "Data Analysis", "Python",
            "Pandas", "Power BI", "Tableau", "Statistics"
        ],
        "salary": "3 - 8 LPA",
        "roadmap": [
            "Master Excel",
            "Learn SQL",
            "Learn statistics",
            "Study Python and Pandas",
            "Learn Power BI or Tableau",
            "Build data visualization projects"
        ]
    },

    "Java Developer": {
        "skills": [
            "Java", "SQL", "OOP", "Git",
            "Spring Boot", "REST API"
        ],
        "salary": "3 - 9 LPA",
        "roadmap": [
            "Master Java fundamentals",
            "Learn Object Oriented Programming",
            "Study Data Structures",
            "Learn SQL",
            "Learn Spring Boot",
            "Build Java applications"
        ]
    },

    "Web Developer": {
        "skills": [
            "HTML", "CSS", "JavaScript", "React",
            "Flask", "Django", "Node.js"
        ],
        "salary": "2.5 - 7 LPA",
        "roadmap": [
            "Learn HTML",
            "Master CSS",
            "Learn JavaScript",
            "Study frontend frameworks",
            "Learn backend development",
            "Create portfolio projects"
        ]
    }
}


def normalize_skill(skill):
    return skill.lower().strip()


def analyze_career(skills, resume_text=""):

    user_skills = set(
        normalize_skill(skill)
        for skill in skills
    )

    results = []

    for career, profile in CAREER_PROFILES.items():

        required_skills = profile["skills"]

        matched = []

        missing = []

        for skill in required_skills:

            if normalize_skill(skill) in user_skills:
                matched.append(skill)
            else:
                missing.append(skill)

        total = len(required_skills)

        match_percentage = round(
            (len(matched) / total) * 100
        ) if total else 0

        results.append({
            "career": career,
            "match": match_percentage,
            "matched_skills": matched,
            "missing_skills": missing,
            "salary": profile["salary"],
            "roadmap": profile["roadmap"]
        })

    results.sort(
        key=lambda x: x["match"],
        reverse=True
    )

    best_career = results[0] if results else None

    readiness = 0

    if best_career:
        readiness = best_career["match"]

    recommendations = []

    if best_career:

        for skill in best_career["missing_skills"]:

            recommendations.append(
                f"Learn {skill} to improve your "
                f"{best_career['career']} career readiness."
            )

    if resume_text:

        text = resume_text.lower()

        if "project" not in text:
            recommendations.append(
                "Add practical projects to your resume."
            )

        if "experience" not in text:
            recommendations.append(
                "Include internships or practical experience."
            )

        if "certification" not in text:
            recommendations.append(
                "Consider adding relevant certifications."
            )

    return {
        "best_career": best_career,
        "careers": results,
        "readiness": readiness,
        "recommendations": recommendations[:10]
    }