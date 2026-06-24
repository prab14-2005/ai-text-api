from app.services.ai_service import generate_response
from app.utils.prompts import EMAIL_PROMPT


def generate_email(
    purpose: str,
    tone: str,
    recipient: str
) -> str:
    prompt = EMAIL_PROMPT.format(
        purpose=purpose,
        tone=tone,
        recipient=recipient
    )

    return generate_response(prompt)