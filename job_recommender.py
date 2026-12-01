
# job_recommender.py

JOB_DATABASE = [
    {
        "title": "Python Developer Intern",
        "company": "Tech Solutions",
        "type": "Internship",
        "skills": ["Python", "SQL", "Git"],
        "description": "Work on Python-based applications.",
        "location": "Remote",
        "experience": "Fresher"
    },
    {
        "title": "Software Developer",
        "company": "Code Systems",
        "type": "Full Time",
        "skills": ["Python", "DSA", "Git", "SQL"],
        "description": "Develop and maintain software applications.",
        "location": "India",
        "experience": "Fresher"
    },
    {
        "title": "Data Analyst Intern",
        "company": "Data World",
        "type": "Internship",
        "skills": ["Python", "SQL", "Excel", "Pandas"],
        "description": "Analyze data and prepare reports.",
        "location": "Remote",
        "experience": "Fresher"
    },
    {
        "title": "Machine Learning Intern",
        "company": "AI Labs",
        "type": "Internship",
        "skills": ["Python", "Machine Learning", "Pandas"],
        "description": "Work on machine learning projects.",
        "location": "India",
        "experience": "Fresher"
    },
    {
        "title": "Web Developer",
        "company": "Web Creators",
        "type": "Full Time",
        "skills": ["HTML", "CSS", "JavaScript", "Python"],
        "description": "Build and maintain web applications.",
        "location": "Remote",
        "experience": "Fresher"
    }
]


def recommend_jobs(student_skills, job_type="All"):

    student_skills = [
        skill.strip().lower()
        for skill in student_skills
        if skill.strip()
    ]

    recommendations = []

    for job in JOB_DATABASE:

        if job_type != "All" and job["type"] != job_type:
            continue

        required_skills = [
            skill.lower() for skill in job["skills"]
        ]

        matched = [
            skill for skill in required_skills
            if skill in student_skills
        ]

        missing = [
            skill for skill in job["skills"]
            if skill.lower() not in student_skills
        ]

        score = (
            len(matched) / len(required_skills) * 100
            if required_skills else 0
        )

        recommendations.append({
            "title": job["title"],
            "company": job["company"],
            "type": job["type"],
            "skills": job["skills"],
            "description": job["description"],
            "location": job["location"],
            "experience": job["experience"],
            "matched_skills": matched,
            "missing_skills": missing,
            "match_score": round(score, 2)
        })

    return sorted(
        recommendations,
        key=lambda item: item["match_score"],
        reverse=True
    )
