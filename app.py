from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import login_required, current_user
from database import get_student_profile
from ai.career_predictor import predict_career
from ai.roadmap import generate_roadmap, LEARNING_RESOURCES
from ai.skill_gap import analyze_skill_gap
from ai.chatbot import generate_response
from resume_analyzer import analyze_resume
from career_intelligence import analyze_career

import os
from job_recommender import recommend_jobs
from flask import request, render_template
from werkzeug.utils import secure_filename

from ai.resume_analyzer import analyze_resume
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

from mock_interview import (
    generate_interview,
    evaluate_answer,
    calculate_interview_result
)

from database import (
    init_db,
    register_user,
    get_user_by_email,
    get_user_by_id,
    verify_password,
    save_student_profile,
    get_student_profile
)

from job_recommender import recommend_jobs, JOB_DATABASE

from database import (
    save_job_application,
    get_job_applications,
    update_job_application_status,
    delete_job_application
)

from skill_certification import (
    SKILL_QUIZZES,
    get_skill_quiz,
    evaluate_skill_quiz
)

from database import (
    save_skill_assessment,
    get_skill_assessment_history,
    get_skill_certificates
)
from flask import send_file 
from certificate_generator import generate_certificate
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = "career_mentor_secret_key_2026"

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

UPLOAD_FOLDER = os.path.join(
    app.root_path,
    "uploads",
    "resumes"
)

ALLOWED_EXTENSIONS = {"pdf"}
MAX_CONTENT_LENGTH = 5 * 1024 * 1024

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)



# Initialize database
init_db()


class User(UserMixin):

    def __init__(self, user_id, name, email):
        self.id = str(user_id)
        self.name = name
        self.email = email


@login_manager.user_loader
def load_user(user_id):
    user = get_user_by_id(user_id)

    if user:
        return User(
            user["id"],
            user["name"],
            user["email"]
        )

    return None

@app.route("/")
def home():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("Please fill all required fields.", "danger")

        elif password != confirm_password:
            flash("Passwords do not match.", "danger")

        elif len(password) < 8:
            flash("Password must be at least 8 characters.", "danger")

        else:

            success = register_user(name, email, password)

            if success:
                flash("Registration successful! Please login.", "success")
                return redirect(url_for("login"))

            else:
                flash("Email already registered.", "danger")

    return render_template("register.html")

# Login route
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user_data = get_user_by_email(email)

        if user_data and verify_password(user_data, password):

            user = User(
                user_data["id"],
                user_data["name"],
                user_data["email"]
            )

            login_user(user)

            return redirect(url_for("dashboard"))

        else:
            flash("Invalid email or password.", "danger")

    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("You have been logged out.", "success")

    return redirect(url_for("login"))

# Dashboard route
@app.route("/dashboard")
@login_required
def dashboard():

    profile = get_student_profile(int(current_user.id))

    # Default dashboard values
    profile_completion = 0
    predicted_career = "Complete Your Profile"
    career_recommendations = []
    skill_percentage = 0
    existing_skills = []
    missing_skills = []
    target_career = "Not Selected"
    roadmap_count = 0

    if profile:

        # Profile completion
        fields = [
            profile["degree"],
            profile["branch"],
            profile["semester"],
            profile["cgpa"],
            profile["interests"],
            profile["skills"],
            profile["skill_level"],
            profile["career_goal"],
            profile["preferred_domain"]
        ]

        completed_fields = sum(
            1 for field in fields if field is not None and str(field).strip()
        )

        profile_completion = round(
            (completed_fields / len(fields)) * 100
        )

        # Skills
        skills_text = profile["skills"] or ""

        student_skills = [
            skill.strip()
            for skill in skills_text.split(",")
            if skill.strip()
        ]

        interests_text = profile["interests"] or ""

        student_interests = [
            interest.strip()
            for interest in interests_text.split(",")
            if interest.strip()
        ]

        # Convert to ML feature format
        prediction_inputs = [
            item.lower().replace(" ", "_")
            for item in student_skills + student_interests
        ]

        # Career Prediction
        if prediction_inputs:

            predicted_career, career_recommendations = predict_career(
                prediction_inputs
            )

            career_recommendations = career_recommendations[:5]

        # Target career
        target_career = profile["career_goal"]

        if not target_career or target_career == "Not Sure":
            target_career = profile["preferred_domain"]

        # Skill Gap Analysis
        if target_career:

            skill_analysis = analyze_skill_gap(
                student_skills,
                target_career
            )

            skill_percentage = skill_analysis["completion_percentage"]

            existing_skills = skill_analysis["existing_skills"]

            missing_skills = skill_analysis["missing_skills"]

            # Roadmap
            roadmap = generate_roadmap(
                student_skills,
                target_career
            )

            roadmap_count = len(roadmap)

    else:
        career_recommendations = []

    return render_template(
        "dashboard.html",
        profile=profile,
        profile_completion=profile_completion,
        predicted_career=predicted_career,
        career_recommendations=career_recommendations,
        skill_percentage=skill_percentage,
        existing_skills=existing_skills,
        missing_skills=missing_skills,
        target_career=target_career,
        roadmap_count=roadmap_count
    )


@app.route("/my-profile")
@login_required
def my_profile():

    return redirect(url_for("profile"))

# Profile route
@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    profile_data = get_student_profile(int(current_user.id))

    if request.method == "POST":

        degree = request.form.get("degree")
        branch = request.form.get("branch")
        semester = request.form.get("semester")
        cgpa = request.form.get("cgpa")
        interests = request.form.getlist("interests")
        skills = request.form.getlist("skills")
        skill_level = request.form.get("skill_level")
        career_goal = request.form.get("career_goal")
        preferred_domain = request.form.get("preferred_domain")

        try:

            cgpa_value = float(cgpa)

            if cgpa_value < 0 or cgpa_value > 10:
                flash("CGPA must be between 0 and 10.", "danger")

            else:

                save_student_profile(
                    int(current_user.id),
                    degree,
                    branch,
                    semester,
                    cgpa_value,
                    ", ".join(interests),
                    ", ".join(skills),
                    skill_level,
                    career_goal,
                    preferred_domain
                )

                flash("Profile saved successfully!", "success")

                return redirect(url_for("profile"))

        except (ValueError, TypeError):

            flash("Please enter a valid CGPA.", "danger")

    profile_data = get_student_profile(int(current_user.id))

    return render_template(
        "profile.html",
        profile=profile_data
    )


@app.route("/career-prediction")
@login_required
def career_prediction():

    profile = get_student_profile(int(current_user.id))

    if not profile:
        flash("Please complete your student profile first.", "warning")
        return redirect(url_for("profile"))

    # Get skills from student profile
    skills = profile["skills"] or ""

    # Convert comma-separated skills into list
    skill_list = [
        skill.strip().lower().replace(" ", "_")
        for skill in skills.split(",")
        if skill.strip()
    ]

    # Add interests
    interests = profile["interests"] or ""

    interest_list = [
        interest.strip().lower().replace(" ", "_")
        for interest in interests.split(",")
        if interest.strip()
    ]

    # Combine skills and interests
    all_skills = list(set(skill_list + interest_list))

    # Career prediction
    predicted_career, recommendations = predict_career(all_skills)

    # Top 5 recommendations
    top_recommendations = recommendations[:5]

    return render_template(
        "career_prediction.html",
        predicted_career=predicted_career,
        recommendations=top_recommendations,
        profile=profile
    )

# Career prediction route
@app.route("/predict-career")
@login_required
def predict_my_career():

    profile = get_student_profile(int(current_user.id))

    if not profile:
        flash("Please complete your profile first!", "warning")
        return redirect(url_for("profile"))

    # Get student skills
    skills = profile["skills"] or ""

    # Convert comma-separated skills into list
    student_skills = [
        skill.strip().lower().replace(" ", "_")
        for skill in skills.split(",")
    ]

    # AI Career Prediction
    career, recommendations = predict_career(student_skills)

    return render_template(
        "career_result.html",
        career=career,
        recommendations=recommendations,
        profile=profile
    )



# Skill gap route
@app.route("/skill-gap")
@login_required
def skill_gap():

    profile = get_student_profile(int(current_user.id))

    if not profile:
        flash("Please complete your profile first.", "warning")
        return redirect(url_for("profile"))

    # Student skills
    skills_text = profile["skills"] or ""

    student_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    # Target career
    target_career = profile["career_goal"]

    if not target_career or target_career == "Not Sure":
        target_career = profile["preferred_domain"]

    if not target_career:
        flash("Please select your career goal in your profile.", "warning")
        return redirect(url_for("profile"))

    # Analyze skill gap
    result = analyze_skill_gap(
        student_skills,
        target_career
    )

    return render_template(
        "skill_gap.html",
        result=result
    )





# Roadmap route
@app.route("/roadmap")
@login_required
def learning_roadmap():

    profile = get_student_profile(int(current_user.id))

    if not profile:
        flash("Please complete your profile first.", "warning")
        return redirect(url_for("profile"))

    # Get current skills
    skills_text = profile["skills"] or ""

    student_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    # Get target career
    target_career = profile["career_goal"]

    if not target_career or target_career == "Not Sure":
        target_career = profile["preferred_domain"]

    if not target_career:
        flash("Please select your career goal.", "warning")
        return redirect(url_for("profile"))

    # Generate roadmap
    roadmap = generate_roadmap(
        student_skills,
        target_career
    )

    return render_template(
        "roadmap.html",
        roadmap=roadmap,
        target_career=target_career,
         learning_resources=LEARNING_RESOURCES

    )

# Chatbot route
@app.route("/chatbot")
@login_required
def chatbot():

    profile = get_student_profile(int(current_user.id))

    return render_template(
        "chatbot.html",
        profile=profile
    )


@app.route("/chatbot-response", methods=["POST"])
@login_required
def chatbot_response():

    message = request.json.get("message", "")

    profile = get_student_profile(int(current_user.id))

    context = {}

    if profile:

        profile_data = {
            "skills": profile["skills"],
            "career_goal": profile["career_goal"],
            "interests": profile["interests"],
            "skill_level": profile["skill_level"]
        }

    else:

        profile_data = {}

    response = generate_response(
        message,
        profile_data
    )

    context = {}

    if profile:
        context = {
            "skills": profile["skills"] or "",
            "career_goal": profile["career_goal"] or "",
            "branch": profile["branch"] or ""
        }

    response = generate_response(message, context)

    return jsonify({
        "response": response
    })


# 4. New Resume Analyzer route
@app.route("/resume-analyzer", methods=["GET", "POST"])
@login_required
def resume_analyzer():

    result = None

    if request.method == "POST":

        if "resume" not in request.files:
            flash("Please upload your resume.", "danger")
            return redirect(request.url)

        file = request.files["resume"]

        if file.filename == "":
            flash("Please select a file.", "danger")
            return redirect(request.url)

        if not file.filename.lower().endswith(".pdf"):
            flash("Only PDF files are allowed.", "danger")
            return redirect(request.url)

        import os

        upload_folder = "uploads"

        os.makedirs(upload_folder, exist_ok=True)

        filepath = os.path.join(
            upload_folder,
            file.filename
        )

        file.save(filepath)

        try:
            result = analyze_resume(filepath)

        except Exception as e:
            flash(f"Resume analysis failed: {e}", "danger")

        finally:
            if os.path.exists(filepath):
                os.remove(filepath)

    return render_template(
        "resume_analyzer.html",
        result=result
    )

@app.route("/career-intelligence", methods=["GET", "POST"])
@login_required
def career_intelligence():

    career_result = None

    resume_result = None

    if request.method == "POST":

        if "resume" not in request.files:
            flash("Please upload your resume.", "danger")
            return redirect(request.url)

        file = request.files["resume"]

        if file.filename == "":
            flash("Please select a resume.", "danger")
            return redirect(request.url)

        if not file.filename.lower().endswith(".pdf"):
            flash("Please upload a PDF file.", "danger")
            return redirect(request.url)

        import os
        import uuid

        os.makedirs("uploads", exist_ok=True)

        filename = str(uuid.uuid4()) + ".pdf"

        filepath = os.path.join("uploads", filename)

        file.save(filepath)

        try:

            resume_result = analyze_resume(filepath)

            career_result = analyze_career(
                resume_result["skills"],
                resume_result["resume_text"]
            )

        except Exception as e:

            flash(
                f"Career analysis error: {str(e)}",
                "danger"
            )

        finally:

            if os.path.exists(filepath):
                os.remove(filepath)

    return render_template(
        "career_intelligence.html",
        career_result=career_result,
        resume_result=resume_result
    )

# ================= MOCK INTERVIEW MODULE =================

@app.route("/mock-interview", methods=["GET", "POST"])
def mock_interview():

    if not current_user.is_authenticated:
        return redirect(url_for("login"))

    if request.method == "POST":

        role = request.form.get("role", "Software Engineer")
        interview_type = request.form.get("interview_type", "Mixed")
        difficulty = request.form.get("difficulty", "Medium")

        count = int(request.form.get("count", 5))

        count = max(1, min(count, 15))

        questions = generate_interview(
            role=role,
            interview_type=interview_type,
            difficulty=difficulty,
            count=count
        )



        session["interview_questions"] = questions
        session["interview_answers"] = []
        session["interview_evaluations"] = []
        session["interview_role"] = role
        session["interview_type"] = interview_type
        session["interview_difficulty"] = difficulty
        session["interview_index"] = 0

        return redirect(url_for("interview_question"))

    return render_template("mock_interview.html")


# Interview questions
@app.route("/interview-question", methods=["GET", "POST"])
def interview_question():

    if not current_user.is_authenticated:
        return redirect(url_for("login"))

    questions = session.get("interview_questions", [])
    answers = session.get("interview_answers", [])
    evaluations = session.get("interview_evaluations", [])

    if not questions:
        return redirect(url_for("mock_interview"))

    index = session.get("interview_index", 0)

    if index >= len(questions):
        return redirect(url_for("interview_result"))

    if request.method == "POST":

        answer = request.form.get("answer", "").strip()

        if not answer:
            flash("Please enter your answer before continuing.")
            return redirect(url_for("interview_question"))

        current_question = questions[index]["question"]

        evaluation = evaluate_answer(
            question=current_question,
            answer=answer,
            role=session.get("interview_role", "Software Engineer")
        )

        answers.append(answer)
        evaluations.append(evaluation)

        session["interview_answers"] = answers
        session["interview_evaluations"] = evaluations
        session["interview_index"] = index + 1

        if index + 1 >= len(questions):
            return redirect(url_for("interview_result"))

        return redirect(url_for("interview_question"))

    return render_template(
        "interview_question.html",
        question=questions[index],
        question_number=index + 1,
        total_questions=len(questions),
        role=session.get("interview_role"),
        difficulty=session.get("interview_difficulty")
    )


# Interview Result
@app.route("/interview-result")
def interview_result():

    if not current_user.is_authenticated:
        return redirect(url_for("login"))

    evaluations = session.get("interview_evaluations", [])

    if not evaluations:
        return redirect(url_for("mock_interview"))

    result = calculate_interview_result(evaluations)

    return render_template(
        "interview_result.html",
        result=result,
        evaluations=evaluations,
        questions=session.get("interview_questions", []),
        answers=session.get("interview_answers", []),
        role=session.get("interview_role", "Software Engineer"),
        interview_type=session.get("interview_type", "Mixed"),
        difficulty=session.get("interview_difficulty", "Medium")
    )


# Restart Interview
@app.route("/restart-interview")
def restart_interview():

    if not current_user.is_authenticated:
        return redirect(url_for("login"))

    session.pop("interview_questions", None)
    session.pop("interview_answers", None)
    session.pop("interview_evaluations", None)
    session.pop("interview_index", None)
    session.pop("interview_role", None)
    session.pop("interview_type", None)
    session.pop("interview_difficulty", None)

    return redirect(url_for("mock_interview"))

# ================= END MOCK INTERVIEW MODULE =================


# ==========================================
# JOB RECOMMENDATIONS
# ==========================================

@app.route("/job-recommendations", methods=["GET", "POST"])
@login_required
def job_recommendations():

    from database import get_student_profile

    user_id = current_user.id
    profile = get_student_profile(user_id)

    student_skills = []

    if profile and profile["skills"]:
        student_skills = [
            skill.strip()
            for skill in profile["skills"].split(",")
            if skill.strip()
        ]

    job_type = request.form.get("job_type", "All") if request.method == "POST" else "All"

    jobs = recommend_jobs(student_skills, job_type)

    return render_template(
        "job_recommendations.html",
        jobs=jobs,
        student_skills=student_skills,
        job_type=job_type
    )


# ==========================================
# SAVE JOB
# ==========================================

@app.route("/save-job", methods=["POST"])
@login_required
def save_job():

    from database import get_student_profile

    user_id = current_user.id

    job_title = request.form.get("job_title", "").strip()
    company = request.form.get("company", "").strip()

    job = next(
        (
            item for item in JOB_DATABASE
            if item["title"] == job_title
            and item["company"] == company
        ),
        None
    )

    if not job:
        flash("Job not found.", "warning")
        return redirect(url_for("job_recommendations"))

    profile = get_student_profile(user_id)
    student_skills = []

    if profile and profile["skills"]:
        student_skills = [
            skill.strip().lower()
            for skill in profile["skills"].split(",")
        ]

    required = [skill.lower() for skill in job["skills"]]
    matched = [skill for skill in required if skill in student_skills]

    score = round(len(matched) / len(required) * 100, 2) if required else 0

    saved = save_job_application(
        user_id,
        job["title"],
        job["company"],
        job["type"],
        job["location"],
        score
    )

    if saved:
        flash("Job saved successfully!", "success")
    else:
        flash("This job is already saved!", "warning")

    return redirect(url_for("job_recommendations"))


# ==========================================
# MY APPLICATIONS
# ==========================================

@app.route("/my-applications")
@login_required
def my_applications():

    user_id = current_user.id
    applications = get_job_applications(user_id)

    return render_template(
        "my_applications.html",
        applications=applications
    )


# ==========================================
# UPDATE APPLICATION
# ==========================================

@app.route("/update-application/<int:application_id>", methods=["POST"])
@login_required
def update_application(application_id):

    user_id = current_user.id
    status = request.form.get("status", "")

    updated = update_job_application_status(
        user_id,
        application_id,
        status
    )

    if updated:
        flash("Application status updated!", "success")
    else:
        flash("Unable to update application.", "warning")

    return redirect(url_for("my_applications"))


# ==========================================
# DELETE APPLICATION
# ==========================================

@app.route("/delete-application/<int:application_id>", methods=["POST"])
@login_required
def delete_application(application_id):

    user_id = current_user.id

    deleted = delete_job_application(
        user_id,
        application_id
    )

    if deleted:
        flash("Application deleted successfully!", "success")
    else:
        flash("Application not found.", "warning")

    return redirect(url_for("my_applications"))


# ==========================================
# SKILL CERTIFICATION HOME
# ==========================================

@app.route("/skill-certification")
@login_required
def skill_certification():

    skills = list(SKILL_QUIZZES.keys())

    return render_template(
        "skill_certification.html",
        skills=skills
    )


@app.route("/download-certificate/<certificate_code>")
@login_required
def download_certificate(certificate_code):

    certificates = get_skill_certificates(current_user.id)

    # Check certificate belongs to logged-in user
    certificate = next(
        (
            item for item in certificates
            if item["certificate_code"] == certificate_code
        ),
        None
    )

    if not certificate:
        flash("Certificate not found.", "danger")
        return redirect(url_for("skill_achievements"))

    student_name = (
        getattr(current_user, "username", None)
        or getattr(current_user, "name", None)
        or getattr(current_user, "email", None)
        or "Student"
    )

    filepath = generate_certificate(
        student_name=student_name,
        skill=certificate["skill"],
        score=certificate["score"],
        certificate_code=certificate["certificate_code"]
    )

    return send_file(
        filepath,
        as_attachment=True,
        download_name=f"{certificate_code}.pdf",
        mimetype="application/pdf"
    )


# ==========================================
# START SKILL TEST
# ==========================================

@app.route("/start-skill-test/<skill>")
@login_required
def start_skill_test(skill):

    if skill not in SKILL_QUIZZES:
        flash("Invalid skill selected.", "warning")
        return redirect(url_for("skill_certification"))

    questions = get_skill_quiz(skill)

    if not questions:
        flash("No questions available.", "warning")
        return redirect(url_for("skill_certification"))

    # Store quiz data in session
    session["skill_quiz_skill"] = skill
    session["skill_quiz_questions"] = questions

    # Clear previous result
    session.pop("skill_quiz_result", None)
    session.pop("skill_certificate_code", None)

    return render_template(
        "skill_test.html",
        skill=skill,
        questions=questions
    )


# ==========================================
# SUBMIT SKILL TEST
# ==========================================


@app.route("/submit-skill-test", methods=["POST"])
@login_required
def submit_skill_test():

    skill = session.get("skill_quiz_skill")
    questions = session.get("skill_quiz_questions")

    if not skill or not questions:
        flash("Please start a new skill test.", "warning")
        return redirect(url_for("skill_certification"))

    answers = []

    for index in range(len(questions)):

        answer = request.form.get(f"answer_{index}", "").strip()

        if not answer:
            flash("Please answer all questions.", "warning")
            return redirect(url_for("start_skill_test", skill=skill))

        answers.append(answer)

    try:
        result = evaluate_skill_quiz(skill, answers)

        if result is None:
            flash("Unable to evaluate your test.", "danger")
            return redirect(url_for("skill_certification"))

        certificate_code = save_skill_assessment(
            current_user.id,
            result
        )

        session["skill_quiz_result"] = result
        session["skill_certificate_code"] = certificate_code

        session.pop("skill_quiz_questions", None)
        session.pop("skill_quiz_skill", None)

        return redirect(url_for("skill_test_result"))

    except Exception:
        app.logger.exception("Skill test submission error")
        flash("Something went wrong while saving your result.", "danger")
        return redirect(url_for("skill_certification"))



# ==========================================
# SKILL TEST RESULT
# ==========================================

@app.route("/skill-test-result")
@login_required
def skill_test_result():

    result = session.get("skill_quiz_result")

    if not result:
        flash("No test result found. Please take a test first.", "warning")
        return redirect(url_for("skill_certification"))

    certificate_code = session.get("skill_certificate_code")

    return render_template(
        "skill_test_result.html",
        result=result,
        certificate_code=certificate_code
    )


# ==========================================
# SKILL ACHIEVEMENTS
# ==========================================

@app.route("/skill-achievements")
@login_required
def skill_achievements():

    user_id = current_user.id

    history = get_skill_assessment_history(user_id)
    certificates = get_skill_certificates(user_id)

    return render_template(
        "skill_achievements.html",
        history=history,
        certificates=certificates
    )


# 5. Main
if __name__ == "__main__":
    init_db()
    app.run(debug=True)