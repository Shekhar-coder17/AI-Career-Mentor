
import random

# Interview questions by career role
INTERVIEW_QUESTIONS = {
    "Python Developer": {
        "Technical": [
            "What is the difference between a list and a tuple in Python?",
            "Explain the difference between == and is operators.",
            "What are decorators in Python?",
            "Explain exception handling in Python.",
            "What is the difference between a shallow copy and a deep copy?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a Python Developer?",
            "What are your strengths and weaknesses?",
            "Why should we hire you?",
            "Where do you see yourself in five years?"
        ],
        "Behavioral": [
            "Describe a challenging project you worked on.",
            "How do you handle deadlines?",
            "Tell me about a time you solved a difficult problem.",
            "How do you handle criticism?",
            "Describe a situation where you worked in a team."
        ]
    },

    "Software Engineer": {
        "Technical": [
            "What is the difference between a process and a thread?",
            "Explain Object-Oriented Programming.",
            "What are the four pillars of OOP?",
            "What is a data structure?",
            "Explain the difference between stack and queue."
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to work as a Software Engineer?",
            "What motivates you?",
            "What are your career goals?",
            "Why should we select you?"
        ],
        "Behavioral": [
            "Describe a challenging software project.",
            "How do you debug a software problem?",
            "Tell me about a conflict with a teammate.",
            "How do you manage multiple tasks?",
            "Describe a mistake you made and what you learned."
        ]
    },

    "Data Scientist": {
        "Technical": [
            "What is the difference between supervised and unsupervised learning?",
            "Explain overfitting and underfitting.",
            "What is the purpose of train-test splitting?",
            "Explain precision, recall and F1-score.",
            "What is feature engineering?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why are you interested in Data Science?",
            "What motivates you to learn new technologies?",
            "What are your career goals?",
            "Why should we hire you?"
        ],
        "Behavioral": [
            "Describe a data-related project you completed.",
            "How would you explain a complex analysis to a non-technical person?",
            "Tell me about a problem you solved using data.",
            "How do you handle incomplete data?",
            "Describe your experience working in a team."
        ]
    },

    "AI/ML Engineer": {
        "Technical": [
            "What is Machine Learning?",
            "Explain the difference between AI, ML and Deep Learning.",
            "What is a neural network?",
            "Explain gradient descent.",
            "What is the difference between classification and regression?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to work in Artificial Intelligence?",
            "What AI technologies are you currently learning?",
            "What are your career goals?",
            "Why should we hire you?"
        ],
        "Behavioral": [
            "Describe an AI project you have worked on.",
            "How do you approach learning a new technology?",
            "Tell me about a difficult technical problem.",
            "How do you work under pressure?",
            "Describe a project where you collaborated with others."
        ]
    },

    "Web Developer": {
        "Technical": [
            "What is the difference between HTML, CSS and JavaScript?",
            "What is responsive web design?",
            "Explain the difference between frontend and backend.",
            "What is REST API?",
            "What is the difference between GET and POST?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a Web Developer?",
            "What are your strengths?",
            "What motivates you?",
            "Why should we hire you?"
        ],
        "Behavioral": [
            "Describe a website you developed.",
            "How do you handle bugs in your code?",
            "Tell me about a difficult project.",
            "How do you manage deadlines?",
            "Describe a teamwork experience."
        ]
    }
}


def generate_interview(role, interview_type="Mixed", difficulty="Medium", count=5):

    if role not in INTERVIEW_QUESTIONS:
        role = "Software Engineer"

    questions = []

    if interview_type == "Mixed":
        categories = ["Technical", "HR", "Behavioral"]

        for category in categories:
            questions.extend(
                INTERVIEW_QUESTIONS[role][category]
            )

    elif interview_type in INTERVIEW_QUESTIONS[role]:
        questions.extend(
            INTERVIEW_QUESTIONS[role][interview_type]
        )

    else:
        questions.extend(
            INTERVIEW_QUESTIONS[role]["Technical"]
        )

    random.shuffle(questions)

    selected_questions = questions[:min(count, len(questions))]

    return [
        {
            "question": question,
            "category": interview_type,
            "difficulty": difficulty
        }
        for question in selected_questions
    ]


def evaluate_answer(question, answer, role="Software Engineer"):

    answer = answer.strip()

    if not answer:
        return {
            "score": 0,
            "feedback": "No answer provided.",
            "strengths": [],
            "improvements": [
                "Try answering the question.",
                "Provide relevant examples."
            ]
        }

    words = answer.split()
    word_count = len(words)

    # Basic answer quality scoring
    score = 0

    # Answer length
    if word_count >= 50:
        score += 30
    elif word_count >= 25:
        score += 20
    elif word_count >= 10:
        score += 10
    else:
        score += 5

    # Technical keyword matching
    keywords = [
        "python", "programming", "data", "algorithm",
        "project", "software", "database", "development",
        "machine learning", "technology", "experience",
        "team", "problem", "solution", "method",
        "system", "application", "design", "testing",
        "analysis", "model", "function", "class",
        "communication", "learning", "skill"
    ]

    matched_keywords = [
        keyword for keyword in keywords
        if keyword in answer.lower()
    ]

    score += min(len(matched_keywords) * 5, 30)

    # Answer structure
    if any(word in answer.lower() for word in
           ["because", "therefore", "for example", "such as"]):
        score += 15

    # Relevant question words
    question_words = question.lower().split()

    relevant_words = [
        word for word in question_words
        if len(word) > 4 and word in answer.lower()
    ]

    score += min(len(relevant_words) * 5, 25)

    score = min(score, 100)

    strengths = []
    improvements = []

    if word_count >= 30:
        strengths.append("Good answer length and explanation.")
    else:
        improvements.append("Provide a more detailed explanation.")

    if matched_keywords:
        strengths.append("Relevant technical or professional keywords used.")
    else:
        improvements.append("Include relevant concepts and keywords.")

    if relevant_words:
        strengths.append("Answer contains relevant points from the question.")
    else:
        improvements.append("Focus more directly on the question.")

    if score >= 80:
        feedback = "Excellent answer! Your response demonstrates good understanding."
    elif score >= 60:
        feedback = "Good answer, but you can improve it with more details and examples."
    elif score >= 40:
        feedback = "Average answer. Try explaining concepts more clearly."
    else:
        feedback = "Your answer needs improvement. Provide a structured and relevant response."

    return {
        "score": score,
        "feedback": feedback,
        "strengths": strengths,
        "improvements": improvements,
        "word_count": word_count
    }


def calculate_interview_result(evaluations):

    if not evaluations:
        return {
            "overall_score": 0,
            "grade": "N/A",
            "strengths": [],
            "weaknesses": [],
            "recommendation": "No interview answers available."
        }

    scores = [
        evaluation["score"]
        for evaluation in evaluations
    ]

    overall_score = round(sum(scores) / len(scores))

    if overall_score >= 85:
        grade = "Excellent"
        recommendation = "You are well prepared for interviews."
    elif overall_score >= 70:
        grade = "Good"
        recommendation = "You have good preparation. Continue practicing."
    elif overall_score >= 50:
        grade = "Average"
        recommendation = "Improve your technical knowledge and communication."
    else:
        grade = "Needs Improvement"
        recommendation = "More practice is recommended before interviews."

    all_strengths = []
    all_weaknesses = []

    for evaluation in evaluations:
        all_strengths.extend(evaluation.get("strengths", []))
        all_weaknesses.extend(evaluation.get("improvements", []))

    return {
        "overall_score": overall_score,
        "grade": grade,
        "strengths": list(set(all_strengths)),
        "weaknesses": list(set(all_weaknesses)),
        "recommendation": recommendation,
        "total_questions": len(evaluations)
    }
