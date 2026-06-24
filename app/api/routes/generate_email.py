from fastapi import APIRouter

from app.schemas.generate_email import (
    GenerateEmailRequest,
    GenerateEmailResponse
)

from app.services.email_service import (
    generate_email
)

router = APIRouter(
    prefix="/generate-email",
    tags=["Generate Email"]
)


@router.post(
    "",
    response_model=GenerateEmailResponse
)
def create_email(
    request: GenerateEmailRequest
):
    result = generate_email(
        request.purpose,
        request.tone,
        request.recipient
    )

    return GenerateEmailResponse(
        email=result
    )