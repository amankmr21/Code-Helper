"""Core workflow for code analysis."""

from .llm_client import request_analysis
from .prompts import SYSTEM_PROMPT, build_user_prompt


def analyze_code(code_text: str, language_hint: str | None = None) -> str:
    user_prompt = build_user_prompt(code_text=code_text, language_hint=language_hint)
    return request_analysis(system_prompt=SYSTEM_PROMPT, user_prompt=user_prompt)
