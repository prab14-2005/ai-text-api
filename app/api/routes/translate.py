from fastapi import APIRouter

from app.schemas.translate import (
    TranslateRequest,
    TranslateResponse
)

from app.services.translate_service import (
    translate_text
)

router = APIRouter(
    prefix="/translate",
    tags=["Translate"]
)


@router.post(
    "",
    response_model=TranslateResponse
)
def translate(
    request: TranslateRequest
):
    result = translate_text(
        request.text,
        request.target_language
    )

    return TranslateResponse(
        translated_text=result
    )