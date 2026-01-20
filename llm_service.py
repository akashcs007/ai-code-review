
import openai
import hashlib

CACHE = {}

SYSTEM_PROMPT = """
You are a senior software engineer performing code review.
Return JSON with: issue, severity, explanation, fix.
"""

class LLMService:
    def __init__(self, api_key: str):
        openai.api_key = api_key

    def review(self, code: str, ast_info: dict):
        key = hashlib.md5(code.encode()).hexdigest()

        if key in CACHE:
            return CACHE[key]

        prompt = f"AST INFO: {ast_info}\nCODE:\n{code}"

        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ]
        )

        result = resp["choices"][0]["message"]["content"]
        CACHE[key] = result
        return result
