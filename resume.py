from llm import safe_llm_call
from utils import safe_json_parse


def extract_topics(resume):
    prompt = f"""
Extract the main technical topics from this resume.

Return ONLY a JSON list.

Example:
["Python", "Machine Learning", "SQL"]

Resume:
{resume}
"""

    text = safe_llm_call(prompt)
    return safe_json_parse(text)