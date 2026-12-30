
import sqlite3
import bcrypt

from pathlib import Path


# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

DB_PATH = Path(__file__).resolve().parent / "users.db"


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_connection():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    # Enforce foreign-key relationships
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# --------------------------------------------------
# CREATE DATABASE TABLES
# --------------------------------------------------

def create_database():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                image_filename TEXT,
                predicted_class TEXT NOT NULL,
                confidence REAL NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_prediction_user
            ON prediction_history(user_id)
        """)

        conn.commit()

    finally:
        conn.close()


# --------------------------------------------------
# REGISTER USER
# --------------------------------------------------

def register_user(username, email, password):

    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return False, "All fields are required."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password is too long."

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    conn = get_connection()

    try:

        conn.execute("""
            INSERT INTO users (
                username,
                email,
                password
            )
            VALUES (?, ?, ?)
        """, (
            username,
            email,
            hashed_password
        ))

        conn.commit()

        return True, "Registration successful!"

    except sqlite3.IntegrityError:

        return False, "Username or email already exists."

    finally:
        conn.close()


# --------------------------------------------------
# LOGIN USER
# --------------------------------------------------

def login_user(username, password):

    if not username or not password:
        return False

    if len(password.encode("utf-8")) > 72:
        return False

    conn = get_connection()

    try:

        result = conn.execute("""
            SELECT password
            FROM users
            WHERE username = ?
        """, (username.strip(),)).fetchone()

        if result is None:
            return False

        stored_password = result["password"]

        if isinstance(stored_password, str):
            stored_password = stored_password.encode("utf-8")

        return bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password
        )

    except (ValueError, TypeError):
        return False

    finally:
        conn.close()


# --------------------------------------------------
# GET USER ID
# --------------------------------------------------

def get_user_id(username):

    conn = get_connection()

    try:

        result = conn.execute("""
            SELECT id
            FROM users
            WHERE username = ?
        """, (username.strip(),)).fetchone()

        return result["id"] if result else None

    finally:
        conn.close()

# --------------------------------------------------
# GET USER EMAIL
# --------------------------------------------------

def get_user_email(user_id):

    conn = get_connection()

    try:
        result = conn.execute("""
            SELECT email
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()

        return result["email"] if result else ""

    finally:
        conn.close()


# --------------------------------------------------
# SAVE PREDICTION
# --------------------------------------------------

def save_prediction(
    user_id,
    image_filename,
    predicted_class,
    confidence
):

    if user_id is None:
        raise ValueError("User ID is required.")

    if not predicted_class:
        raise ValueError("Predicted class is required.")

    confidence = float(confidence)

    if not 0 <= confidence <= 100:
        raise ValueError("Confidence must be between 0 and 100.")

    conn = get_connection()

    try:

        conn.execute("""
            INSERT INTO prediction_history (
                user_id,
                image_filename,
                predicted_class,
                confidence
            )
            VALUES (?, ?, ?, ?)
        """, (
            user_id,
            image_filename,
            predicted_class,
            confidence
        ))

        conn.commit()

    finally:
        conn.close()


# --------------------------------------------------
# GET DASHBOARD STATISTICS
# --------------------------------------------------

def get_prediction_stats(user_id):

    conn = get_connection()

    try:

        result = conn.execute("""
            SELECT
                COUNT(*) AS total,

                SUM(
                    CASE
                        WHEN lower(predicted_class) LIKE '%healthy%'
                        THEN 1
                        ELSE 0
                    END
                ) AS healthy

            FROM prediction_history
            WHERE user_id = ?

        """, (user_id,)).fetchone()

        total = result["total"] or 0
        healthy = result["healthy"] or 0

        diseases = total - healthy

        health_percentage = (
            (healthy / total) * 100
            if total > 0
            else 0
        )

        return {
            "total": total,
            "healthy": healthy,
            "diseases": diseases,
            "health_percentage": health_percentage
        }

    finally:
        conn.close()


# --------------------------------------------------
# GET RECENT PREDICTIONS
# --------------------------------------------------

def get_recent_predictions(user_id, limit=5):

    limit = max(1, min(int(limit), 100))

    conn = get_connection()

    try:

        results = conn.execute("""
            SELECT
                image_filename,
                predicted_class,
                confidence,
                created_at

            FROM prediction_history

            WHERE user_id = ?

            ORDER BY id DESC

            LIMIT ?

        """, (user_id, limit)).fetchall()

        return [dict(row) for row in results]

    finally:
        conn.close()

# --------------------------------------------------
# GET DISEASE-WISE DISTRIBUTION
# --------------------------------------------------

def get_disease_distribution(user_id):

    conn = get_connection()

    try:
        results = conn.execute("""
            SELECT
                predicted_class,
                COUNT(*) AS count
            FROM prediction_history
            WHERE user_id = ?
              AND lower(predicted_class) NOT LIKE '%healthy%'
            GROUP BY predicted_class
            ORDER BY count DESC
        """, (user_id,)).fetchall()

        return [dict(row) for row in results]

    finally:
        conn.close()


# --------------------------------------------------
# GET DAILY PREDICTION ACTIVITY
# --------------------------------------------------

def get_daily_prediction_activity(user_id):

    conn = get_connection()

    try:
        results = conn.execute("""
            SELECT
                date(created_at) AS prediction_date,
                COUNT(*) AS total,
                SUM(
                    CASE
                        WHEN lower(predicted_class) LIKE '%healthy%'
                        THEN 1
                        ELSE 0
                    END
                ) AS healthy,
                SUM(
                    CASE
                        WHEN lower(predicted_class) NOT LIKE '%healthy%'
                        THEN 1
                        ELSE 0
                    END
                ) AS diseases

            FROM prediction_history

            WHERE user_id = ?
              AND date(created_at) >= date('now', '-6 days')

            GROUP BY date(created_at)
            ORDER BY prediction_date
        """, (user_id,)).fetchall()

        return [dict(row) for row in results]

    finally:
        conn.close()

# --------------------------------------------------
# GET ALL DASHBOARD DATA (OPTIMIZED)
# --------------------------------------------------

def get_dashboard_data(user_id):

    conn = get_connection()

    try:
        # 1. Dashboard statistics
        stats_result = conn.execute("""
            SELECT
                COUNT(*) AS total,
                SUM(
                    CASE
                        WHEN lower(predicted_class) LIKE '%healthy%'
                        THEN 1 ELSE 0
                    END
                ) AS healthy
            FROM prediction_history
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        total = stats_result["total"] or 0
        healthy = stats_result["healthy"] or 0
        diseases = total - healthy

        stats = {
            "total": total,
            "healthy": healthy,
            "diseases": diseases,
            "health_percentage": (
                healthy / total * 100 if total else 0
            )
        }

        # 2. Recent predictions
        recent_predictions = conn.execute("""
            SELECT
                image_filename,
                predicted_class,
                confidence,
                created_at
            FROM prediction_history
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 5
        """, (user_id,)).fetchall()

        # 3. Disease distribution
        disease_results = conn.execute("""
            SELECT
                predicted_class,
                COUNT(*) AS count
            FROM prediction_history
            WHERE user_id = ?
              AND lower(predicted_class) NOT LIKE '%healthy%'
            GROUP BY predicted_class
            ORDER BY count DESC
        """, (user_id,)).fetchall()

        # 4. Daily activity
        activity_results = conn.execute("""
            SELECT
                date(created_at) AS prediction_date,
                COUNT(*) AS total,
                SUM(
                    CASE
                        WHEN lower(predicted_class) LIKE '%healthy%'
                        THEN 1 ELSE 0
                    END
                ) AS healthy,
                SUM(
                    CASE
                        WHEN lower(predicted_class) NOT LIKE '%healthy%'
                        THEN 1 ELSE 0
                    END
                ) AS diseases
            FROM prediction_history
            WHERE user_id = ?
              AND date(created_at) >= date('now', '-6 days')
            GROUP BY date(created_at)
            ORDER BY prediction_date
        """, (user_id,)).fetchall()

        return (
            stats,
            [dict(row) for row in recent_predictions],
            [dict(row) for row in disease_results],
            [dict(row) for row in activity_results]
        )

    finally:
        conn.close()

