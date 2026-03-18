import hashlib
import uuid

from config import NUM_QUESTIONS
from resume import extract_topics
from interview_engine import load_questions, generate
from evaluation import evaluate, normalize
from database import (
    store, weakest_topic, topic_difficulty,
    avg_current, avg_previous
)
from utils import is_yes_no_question, low_effort_answers

# ---------- LOAD RESUME ----------
with open("resume.txt", "r", encoding="utf-8") as f:
    resume_text = f.read()

resume_id = hashlib.sha256(resume_text.encode()).hexdigest()
session_id = str(uuid.uuid4())

print(f"📄 Resume ID: {resume_id[:12]}...")
print(f"🧪 Session ID: {session_id}")

# ---------- TOPICS ----------
try:
    resume_topics = extract_topics(resume_text)
    print("📌 Resume Topics:", resume_topics)
except:
    resume_topics = ["General Programming"]
    print("⚠️ Using fallback topics")

# ---------- QUESTIONS ----------
questions = load_questions()

if not questions:
    print("❌ No valid questions found")
    exit()

NUM = min(NUM_QUESTIONS, len(questions))

# ================= ROUND 1 =================
print("\n🟢 ROUND 1")

for i in range(NUM):
    q = questions[i]
    print(f"\nQ{i+1}: {q}")

    ans = input("> ")
    clean = ans.lower().strip()

    if not clean:
        score, fb, weak = 0, "No answer provided.", "No Answer"

    elif clean in low_effort_answers and not is_yes_no_question(q):
        score, fb, weak = 0, "Low-effort answer.", "Low Effort"

    else:
        score, fb, raw = evaluate(q, ans)
        weak = normalize(raw, resume_topics)

    print(f"Score: {score}")
    print(f"Feedback: {fb}")
    print(f"Weak: {weak}")

    store(q, score, weak, fb, resume_id, session_id)

# ================= ROUND 2 =================
topic = weakest_topic(resume_id, session_id)

if topic:
    diff = topic_difficulty(topic, resume_id, session_id)

    print(f"\n⚠️ Weakest Topic: {topic} ({diff})")
    print("\n🟡 ROUND 2")

    for i, q in enumerate(generate(topic, diff), 1):
        print(f"\nFocused Q{i}: {q}")

        ans = input("> ")
        clean = ans.lower().strip()

        if not clean:
            score, fb, weak = 0, "No answer provided.", "No Answer"

        elif clean in low_effort_answers and not is_yes_no_question(q):
            score, fb, weak = 0, "Low-effort answer.", "Low Effort"

        else:
            score, fb, raw = evaluate(q, ans)
            weak = normalize(raw, resume_topics)

        print(f"Score: {score}")
        print(f"Feedback: {fb}")
        print(f"Weak: {weak}")

        store(q, score, weak, fb, resume_id, session_id)

# ================= SUMMARY =================
print("\n📊 SESSION SUMMARY")

curr = avg_current(resume_id, session_id)
prev = avg_previous(resume_id, session_id)

print(f"Current Avg: {round(curr,2) if curr else 0}")

if prev:
    diff = curr - prev
    print(f"Previous Avg: {round(prev,2)}")
    print("Improvement:" if diff > 0 else "Decline:", round(diff,2))
else:
    print("First session.")

print("\n✅ Done")