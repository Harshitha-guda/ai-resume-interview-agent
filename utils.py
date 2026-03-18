import re
import json


def safe_json_parse(text):
    match = re.search(r"\{.*?\}|\[.*?\]", text, re.DOTALL)

    if not match:
        raise ValueError("No JSON found in LLM output")

    json_text = match.group()

    try:
        return json.loads(json_text)

    except json.JSONDecodeError:
        print("⚠️ Bad JSON from LLM:")
        print(text)
        raise


def is_yes_no_question(q):
    starters = (
        "is ", "are ", "can ", "do ", "does ", "did ",
        "should ", "will ", "was ", "were ",
        "has ", "have ", "had "
    )
    return q.lower().strip().startswith(starters)


low_effort_answers = {
    "yes", "no", "idk", "maybe", "ok", "no idea",
    "not sure", "dont know", "don't know"
}