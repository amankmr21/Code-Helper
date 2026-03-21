"""Groq API client wrapper for code analysis."""

import os

from dotenv import load_dotenv
from groq import APIConnectionError, APIStatusError, Groq, RateLimitError

load_dotenv()


def get_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")
    return Groq(api_key=api_key)


def get_model_name() -> str:
    return os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


def request_analysis(system_prompt: str, user_prompt: str) -> str:
    client = get_client()
    model = get_model_name()
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
        )
        content = response.choices[0].message.content
        if not content:
            raise RuntimeError("The model returned an empty response.")
        return content.strip()
    except RateLimitError as exc:
        raise RuntimeError("Rate limit reached on Groq API. Please retry soon.") from exc
    except APIConnectionError as exc:
        raise RuntimeError("Could not connect to Groq API.") from exc
    except APIStatusError as exc:
        raise RuntimeError(f"Groq API error ({exc.status_code}): {exc.message}") from exc
