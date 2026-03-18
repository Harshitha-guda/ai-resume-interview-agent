import re
from llm import safe_llm_call


def load_questions():
    with open("questions.txt", "r", encoding="utf-8") as f:
        text = f.read()

    return [
        re.sub(r"\*\*.*?\*\*", "", q.strip()).replace("\n", " ")
        for q in re.split(r"\n\d+\.\s", text)[1:]
        if q.strip()
    ]


def generate(topic, diff, n=3):
    prompt = f"""
Generate {n} {diff} technical interview questions.

Topic must be strictly: {topic}

Only output numbered questions.
"""

    text = safe_llm_call(prompt)

    return [
        q.strip().replace("\n", " ")
        for q in re.split(r"\n\d+\.\s", text)[1:]
        if q.strip()
    ]