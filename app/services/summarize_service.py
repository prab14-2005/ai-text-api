from app.services.ai_service import generate_response
from app.utils.prompts import SUMMARIZE_PROMPT


def summarize_text(text: str) -> str:
    prompt = SUMMARIZE_PROMPT.format(text=text)

    return generate_response(prompt)