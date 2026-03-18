import os
import time
from groq import Groq
from config import MODEL, RETRIES

# Get API key directly from system environment
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("❌ GROQ_API_KEY not set in system environment.")

client = Groq(api_key=api_key)


def safe_llm_call(prompt, retries=RETRIES):
    for attempt in range(retries):
        try:
            chat = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}]
            )

            text = chat.choices[0].message.content.strip()

            if text:
                return text

        except Exception as e:
            import traceback
            print(f"\n⚠️ LLM error (attempt {attempt+1}):")
            traceback.print_exc()
            time.sleep(1)

    raise RuntimeError("LLM failed after retries")