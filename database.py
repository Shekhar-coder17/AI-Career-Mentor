
import os
import sqlite3
import uuid

import psycopg
from psycopg.rows import dict_row

from werkzeug.security import generate_password_hash, check_password_hash


DB_NAME = "career_mentor.db"
DATABASE_URL = os.environ.get("DATABASE_URL")


# ==================================================
# DATABASE CONNECTION COMPATIBILITY
# ==================================================

class CompatibleCursor:

    def __init__(self, cursor, is_postgres):
        self.cursor = cursor
        self.is_postgres = is_postgres

    def execute(self, query, params=()):
        if self.is_postgres:
            query = query.replace("?", "%s")

        self.cursor.execute(query, params)
        return self

    def __getattr__(self, name):
        return getattr(self.cursor, name)


class CompatibleConnection:

    def __init__(self, connection, is_postgres):
        self.connection = connection
        self.is_postgres = is_postgres

    def cursor(self):
        return CompatibleCursor(
            self.connection.cursor(),
            self.is_postgres
        )

    def __getattr__(self, name):
        return getattr(self.connection, name)


def get_connection():

    if DATABASE_URL:

        database_url = DATABASE_URL.replace(
            "postgres://",
            "postgresql://",
            1
        )

        conn = psycopg.connect(
            database_url,
            row_factory=dict_row
        )

        return CompatibleConnection(conn, True)

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return CompatibleConnection(conn, False)


def is_postgres():
    return bool(DATABASE_URL)


# ==================================================
# INITIALIZE DATABASE
# ==================================================

def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    if is_postgres():

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id SERIAL PRIMARY KEY,
                user_id INTEGER UNIQUE NOT NULL,
                degree TEXT,
                branch TEXT,
                semester INTEGER,
                cgpa DOUBLE PRECISION,
                interests TEXT,
                skills TEXT,
                skill_level TEXT,
                career_goal TEXT,
                preferred_domain TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        required_columns = {
            "semester": "INTEGER",
            "skill_level": "TEXT",
            "career_goal": "TEXT",
            "preferred_domain": "TEXT"
        }

        for column, datatype in required_columns.items():
            cursor.execute(
                f"ALTER TABLE student_profiles "
                f"ADD COLUMN IF NOT EXISTS {column} {datatype}"
            )

    else:

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                degree TEXT,
                branch TEXT,
                semester INTEGER,
                cgpa REAL,
                interests TEXT,
                skills TEXT,
                skill_level TEXT,
                career_goal TEXT,
                preferred_domain TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        cursor.execute("PRAGMA table_info(student_profiles)")
        columns = [row["name"] for row in cursor.fetchall()]

        required_columns = {
            "semester": "INTEGER",
            "skill_level": "TEXT",
            "career_goal": "TEXT",
            "preferred_domain": "TEXT"
        }

        for column, datatype in required_columns.items():
            if column not in columns:
                cursor.execute(
                    f"ALTER TABLE student_profiles "
                    f"ADD COLUMN {column} {datatype}"
                )

    # ==================================================
    # MOCK INTERVIEW HISTORY
    # ==================================================
    
        # ==================================================
    # MOCK INTERVIEW HISTORY
    # ==================================================

    if is_postgres():
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interview_history (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                interview_type TEXT,
                difficulty TEXT,
                total_questions INTEGER,
                score DOUBLE PRECISION,
                grade TEXT,
                strengths TEXT,
                weaknesses TEXT,
                recommendation TEXT,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
    else:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interview_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                interview_type TEXT,
                difficulty TEXT,
                total_questions INTEGER,
                score REAL,
                grade TEXT,
                strengths TEXT,
                weaknesses TEXT,
                recommendation TEXT,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

    # ==================================================
    # JOB APPLICATIONS
    # ==================================================

    if is_postgres():
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS job_applications (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL,
                job_title TEXT NOT NULL,
                company TEXT NOT NULL,
                job_type TEXT,
                location TEXT,
                match_score DOUBLE PRECISION DEFAULT 0,
                status TEXT DEFAULT 'Saved',
                applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, job_title, company)
            )
        """)
    else:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS job_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                job_title TEXT NOT NULL,
                company TEXT NOT NULL,
                job_type TEXT,
                location TEXT,
                match_score REAL DEFAULT 0,
                status TEXT DEFAULT 'Saved',
                applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, job_title, company)
            )
        """)

    # ==================================================
    # SKILL ASSESSMENTS
    # ==================================================

    if is_postgres():
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS skill_assessments (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL,
                skill TEXT NOT NULL,
                total_questions INTEGER,
                correct_answers INTEGER,
                score DOUBLE PRECISION,
                badge TEXT,
                passed INTEGER DEFAULT 0,
                assessment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
    else:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS skill_assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                skill TEXT NOT NULL,
                total_questions INTEGER,
                correct_answers INTEGER,
                score REAL,
                badge TEXT,
                passed INTEGER DEFAULT 0,
                assessment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

    # ==================================================
    # SKILL CERTIFICATES
    # ==================================================

    if is_postgres():
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS skill_certificates (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL,
                skill TEXT NOT NULL,
                certificate_code TEXT UNIQUE NOT NULL,
                score DOUBLE PRECISION,
                badge TEXT,
                issue_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, skill)
            )
        """)
    else:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS skill_certificates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                skill TEXT NOT NULL,
                certificate_code TEXT UNIQUE NOT NULL,
                score REAL,
                badge TEXT,
                issue_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, skill)
            )
        """)

    conn.commit()
    conn.close()


# ==================================================
# REGISTER USER
# ==================================================

def register_user(name, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = generate_password_hash(password)

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()
        return True

    except (sqlite3.IntegrityError, psycopg.IntegrityError):
        return False

    finally:
        conn.close()


# ==================================================
# GET USER BY EMAIL
# ==================================================

def get_user_by_email(email):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    return user


# ==================================================
# GET USER BY ID
# ==================================================

def get_user_by_id(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    )

    user = cursor.fetchone()
    conn.close()

    return user


# ==================================================
# VERIFY PASSWORD
# ==================================================

def verify_password(user, password):

    if user is None:
        return False

    return check_password_hash(user["password"], password)


# ==================================================
# SAVE STUDENT PROFILE
# ==================================================

def save_student_profile(
    user_id,
    degree,
    branch,
    semester,
    cgpa,
    interests,
    skills,
    skill_level,
    career_goal,
    preferred_domain
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO student_profiles (
            user_id,
            degree,
            branch,
            semester,
            cgpa,
            interests,
            skills,
            skill_level,
            career_goal,
            preferred_domain
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

        ON CONFLICT(user_id) DO UPDATE SET
            degree = excluded.degree,
            branch = excluded.branch,
            semester = excluded.semester,
            cgpa = excluded.cgpa,
            interests = excluded.interests,
            skills = excluded.skills,
            skill_level = excluded.skill_level,
            career_goal = excluded.career_goal,
            preferred_domain = excluded.preferred_domain
    """, (
        user_id,
        degree,
        branch,
        semester,
        cgpa,
        interests,
        skills,
        skill_level,
        career_goal,
        preferred_domain
    ))

    conn.commit()
    conn.close()


# ==================================================
# GET STUDENT PROFILE
# ==================================================

def get_student_profile(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM student_profiles WHERE user_id = ?",
        (user_id,)
    )

    profile = cursor.fetchone()
    conn.close()

    return profile


# ==================================================
# SAVE INTERVIEW RESULT
# ==================================================

def save_interview_result(
    user_id,
    role,
    interview_type,
    difficulty,
    total_questions,
    score,
    grade,
    strengths,
    weaknesses,
    recommendation
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO interview_history (
            user_id,
            role,
            interview_type,
            difficulty,
            total_questions,
            score,
            grade,
            strengths,
            weaknesses,
            recommendation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        role,
        interview_type,
        difficulty,
        total_questions,
        score,
        grade,
        strengths,
        weaknesses,
        recommendation
    ))

    conn.commit()
    conn.close()


# ==================================================
# GET INTERVIEW HISTORY
# ==================================================

def get_interview_history(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM interview_history
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    history = cursor.fetchall()
    conn.close()

    return history


# ==================================================
# GET INTERVIEW STATISTICS
# ==================================================

def get_interview_statistics(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_interviews,
            AVG(score) AS average_score,
            MAX(score) AS highest_score
        FROM interview_history
        WHERE user_id = ?
    """, (user_id,))

    stats = cursor.fetchone()
    conn.close()

    return stats


# ==================================================
# SAVE JOB APPLICATION
# ==================================================

def save_job_application(
    user_id,
    job_title,
    company,
    job_type,
    location,
    match_score
):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO job_applications (
                user_id, job_title, company,
                job_type, location, match_score, status
            )
            VALUES (?, ?, ?, ?, ?, ?, 'Saved')
        """, (
            user_id,
            job_title,
            company,
            job_type,
            location,
            match_score
        ))

        conn.commit()
        return True

    except (sqlite3.IntegrityError, psycopg.IntegrityError):
        return False

    finally:
        conn.close()


# ==================================================
# GET USER APPLICATIONS
# ==================================================

def get_job_applications(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM job_applications
        WHERE user_id = ?
        ORDER BY applied_date DESC
    """, (user_id,))

    applications = cursor.fetchall()
    conn.close()

    return applications


# ==================================================
# UPDATE APPLICATION STATUS
# ==================================================

def update_job_application_status(user_id, application_id, status):

    allowed_statuses = [
        "Saved",
        "Applied",
        "Shortlisted",
        "Interview",
        "Rejected",
        "Selected"
    ]

    if status not in allowed_statuses:
        return False

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE job_applications
        SET status = ?
        WHERE id = ? AND user_id = ?
    """, (status, application_id, user_id))

    updated = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return updated


# ==================================================
# DELETE SAVED APPLICATION
# ==================================================

def delete_job_application(user_id, application_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM job_applications
        WHERE id = ? AND user_id = ?
    """, (application_id, user_id))

    deleted = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return deleted


# ==================================================
# SAVE SKILL ASSESSMENT
# ==================================================

def save_skill_assessment(user_id, result):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO skill_assessments (
                user_id,
                skill,
                total_questions,
                correct_answers,
                score,
                badge,
                passed
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            result["skill"],
            result["total"],
            result["correct"],
            result["score"],
            result["badge"],
            1 if result["passed"] else 0
        ))

        certificate_code = None

        if result["passed"]:

            cursor.execute("""
                SELECT certificate_code
                FROM skill_certificates
                WHERE user_id = ? AND skill = ?
            """, (user_id, result["skill"]))

            existing = cursor.fetchone()

            if existing:
                certificate_code = existing["certificate_code"]

            else:
                certificate_code = (
                    "AICM-" + uuid.uuid4().hex[:10].upper()
                )

                cursor.execute("""
                    INSERT INTO skill_certificates (
                        user_id,
                        skill,
                        certificate_code,
                        score,
                        badge
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    user_id,
                    result["skill"],
                    certificate_code,
                    result["score"],
                    result["badge"]
                ))

        conn.commit()
        return certificate_code

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# ==================================================
# GET SKILL ASSESSMENT HISTORY
# ==================================================

def get_skill_assessment_history(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM skill_assessments
        WHERE user_id = ?
        ORDER BY assessment_date DESC
    """, (user_id,))

    history = cursor.fetchall()
    conn.close()

    return history


# ==================================================
# GET SKILL CERTIFICATES
# ==================================================

def get_skill_certificates(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM skill_certificates
        WHERE user_id = ?
        ORDER BY issue_date DESC
    """, (user_id,))

    certificates = cursor.fetchall()
    conn.close()

    return certificates
