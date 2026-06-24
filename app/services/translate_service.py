from app.services.ai_service import generate_response
from app.utils.prompts import TRANSLATE_PROMPT


def translate_text(text: str, language: str) -> str:
    prompt = TRANSLATE_PROMPT.format(
        text=text,
        language=language
    )

    return generate_response(prompt)