import sqlite3
from config import DB_NAME

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id TEXT,
    session_id TEXT,
    question TEXT,
    score INTEGER,
    weak_area TEXT,
    feedback TEXT
)
""")

conn.commit()


def store(q, s, w, f, resume_id, session_id):
    cur.execute("""
    INSERT INTO results
    (resume_id, session_id, question, score, weak_area, feedback)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (resume_id, session_id, q, s, w, f))
    conn.commit()


def weakest_topic(resume_id, session_id):
    cur.execute("""
    SELECT weak_area, AVG(score)
    FROM results
    WHERE resume_id=? AND session_id=? AND weak_area!='No Answer'
    GROUP BY weak_area
    ORDER BY AVG(score) ASC
    LIMIT 1
    """, (resume_id, session_id))

    row = cur.fetchone()
    return row[0] if row else None


def difficulty(score):
    if score is None:
        return "medium"
    return "easy" if score <= 4 else "medium" if score <= 7 else "hard"


def topic_difficulty(topic, resume_id, session_id):
    cur.execute("""
    SELECT AVG(score)
    FROM results
    WHERE resume_id=? AND session_id=? AND weak_area=?
    """, (resume_id, session_id, topic))

    avg = cur.fetchone()[0]
    return difficulty(avg)


def avg_current(resume_id, session_id):
    cur.execute("""
    SELECT AVG(score)
    FROM results
    WHERE resume_id=? AND session_id=?
    """, (resume_id, session_id))
    return cur.fetchone()[0]


def avg_previous(resume_id, session_id):
    cur.execute("""
    SELECT AVG(score)
    FROM results
    WHERE resume_id=? AND session_id!=?
    """, (resume_id, session_id))
    return cur.fetchone()[0]