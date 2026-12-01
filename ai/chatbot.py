def generate_response(message, student_context=None):

    message = message.lower().strip()

    context = student_context or {}

    skills = context.get("skills", "Not specified")
    career = context.get("career_goal", "Not specified")
    branch = context.get("branch", "Not specified")

    # Greeting
    if any(word in message for word in ["hello", "hi", "hey"]):
        return (
            "Hello! 👋 Welcome to AI Career Mentor. "
            "I can help you with career planning, skills, "
            "projects, interviews and learning roadmaps."
        )

    # Career advice
    elif "career" in message or "job" in message:

        return f"""
        🎯 Career Guidance

        Your selected career goal: {career}

        Based on your profile, I recommend:

        1. Build strong technical fundamentals.
        2. Develop practical projects.
        3. Improve communication skills.
        4. Create a professional GitHub portfolio.
        5. Practice technical interviews.

        Your current skills: {skills}

        Start learning consistently and build projects
        related to your target career.
        """

    # Skills
    elif "skill" in message or "learn" in message:

        return f"""
        📚 Skill Development Advice

        Your current skills: {skills}

        Recommended skills to develop:

        1. Python Programming
        2. Data Structures and Algorithms
        3. SQL and Database Management
        4. Git and GitHub
        5. Problem Solving
        6. Communication Skills

        Learn one skill at a time and practice with projects.
        """

    # Projects
    elif "project" in message:

        return f"""
        💡 Project Suggestions

        Based on your career goal ({career}), you can build:

        1. AI Career Recommendation System
        2. Student Performance Prediction
        3. Resume Analyzer
        4. Intelligent Chatbot
        5. Skill Assessment Platform

        Choose one project and complete it with proper
        documentation and GitHub deployment.
        """

    # Interview
    elif "interview" in message:

        return """
        🎤 Interview Preparation Plan

        1. Practice Python programming.
        2. Study Data Structures and Algorithms.
        3. Prepare DBMS and SQL questions.
        4. Understand your college projects.
        5. Practice HR interview questions.
        6. Participate in mock interviews.

        Practice at least 2 coding problems every day.
        """

    # Python
    elif "python" in message:

        return """
        🐍 Python Learning Roadmap

        Beginner:
        - Variables and Data Types
        - Conditions
        - Loops
        - Functions

        Intermediate:
        - OOP
        - File Handling
        - Exception Handling
        - Modules

        Advanced:
        - Flask
        - APIs
        - Machine Learning
        - Automation

        Build projects after every learning stage.
        """

    # Default
    else:

        return f"""
        🤖 AI Career Mentor

        I am your career guidance assistant.

        Your branch: {branch}
        Your career goal: {career}

        You can ask me about:

        - Career guidance
        - Skills to learn
        - Project ideas
        - Python programming
        - Interview preparation
        - Learning roadmaps

        Please ask a specific question so I can guide you.
        """