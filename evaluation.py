from llm import safe_llm_call
from utils import safe_json_parse


def evaluate(q, ans):
    prompt = f"""
You are a strict technical interviewer.

Evaluate the candidate answer.

Rules:
1. If irrelevant → score = 0
2. If no attempt → score = 0
3. Short correct answers are OK

Return ONLY JSON.

{{
"score": integer 0-10,
"feedback": short explanation,
"weak_area": main topic
}}

Question:
{q}

Answer:
{ans}
"""

    text = safe_llm_call(prompt)
    data = safe_json_parse(text)

    return data["score"], data["feedback"], data["weak_area"]


def normalize(topic, resume_topics):
    prompt = f"""
Map the weak area to the closest topic.

Allowed topics:
{resume_topics}

Weak Area:
{topic}

Return ONLY one topic from the allowed list.
"""

    mapped = safe_llm_call(prompt).strip()

    if mapped not in resume_topics:
        return "General Programming"

    return mapped