# AI Career Mentor - Personalized Learning Roadmap

from ai.skill_gap import CAREER_SKILLS, analyze_skill_gap


# Learning resources suggestions
LEARNING_RESOURCES = {
    "Python": "Python Programming - Beginner to Advanced",
    "SQL": "SQL Database Tutorial",
    "Machine Learning": "Machine Learning Fundamentals",
    "Deep Learning": "Deep Learning Fundamentals",
    "Mathematics": "Mathematics for Machine Learning",
    "TensorFlow": "TensorFlow Official Tutorials",
    "Scikit-learn": "Scikit-learn User Guide",
    "Data Analysis": "Data Analysis with Python",
    "Data Visualization": "Data Visualization Fundamentals",
    "Statistics": "Statistics for Data Science",
    "Excel": "Microsoft Excel Data Analysis",
    "Power BI": "Power BI Data Visualization",
    "Java": "Java Programming Course",
    "Data Structures": "Data Structures and Algorithms",
    "Algorithms": "Algorithms Fundamentals",
    "Git": "Git and GitHub Tutorial",
    "HTML": "HTML Web Development",
    "CSS": "CSS Styling Fundamentals",
    "JavaScript": "JavaScript Programming",
    "React": "React Official Tutorial",
    "Flask": "Flask Web Development",
    "Networking": "Computer Networking Fundamentals",
    "Linux": "Linux Command Line",
    "Cybersecurity": "Cybersecurity Fundamentals",
    "Ethical Hacking": "Ethical Hacking Fundamentals",
    "Security Tools": "Cybersecurity Tools Practice",
    "Cloud Computing": "Cloud Computing Fundamentals",
    "AWS": "AWS Cloud Practitioner Learning",
    "Docker": "Docker Getting Started",
    "CI/CD": "CI/CD Pipeline Fundamentals"
}


def generate_roadmap(student_skills, target_career):

    # Analyze skills
    analysis = analyze_skill_gap(
        student_skills,
        target_career
    )

    missing_skills = analysis["missing_skills"]

    roadmap = []

    # If no skills are missing
    if not missing_skills:

        roadmap.append({
            "phase": 1,
            "title": "Advanced Learning & Portfolio",
            "duration": "4 Weeks",
            "skills": ["Advanced Projects", "Portfolio", "Interview Preparation"],
            "tasks": [
                "Build an advanced project related to your career.",
                "Upload your projects to GitHub.",
                "Create a professional portfolio.",
                "Practice technical interview questions."
            ]
        })

        return roadmap

    # Divide skills into groups
    skill_groups = []

    for i in range(0, len(missing_skills), 2):

        group = missing_skills[i:i + 2]

        skill_groups.append(group)

    # Create phases
    for index, group in enumerate(skill_groups):

        phase_skills = group

        tasks = []

        for skill in phase_skills:

            tasks.append(
                f"Learn the fundamentals of {skill}."
            )

            tasks.append(
                f"Practice {skill} with hands-on exercises."
            )

        tasks.append(
            "Complete a mini project using the learned skills."
        )

        roadmap.append({

            "phase": index + 1,

            "title": " & ".join(phase_skills),

            "duration": "2 Weeks",

            "skills": phase_skills,

            "tasks": tasks

        })

    # Final project phase
    roadmap.append({

        "phase": len(roadmap) + 1,

        "title": "Career Portfolio Project",

        "duration": "2 Weeks",

        "skills": ["Project Development", "GitHub", "Portfolio"],

        "tasks": [
            f"Build a project related to {target_career}.",
            "Use the skills learned in previous phases.",
            "Upload the project to GitHub.",
            "Prepare a project explanation for interviews."
        ]

    })

    return roadmap