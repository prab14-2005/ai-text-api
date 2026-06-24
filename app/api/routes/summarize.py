from fastapi import APIRouter

from app.schemas.summarize import (
    SummarizeRequest,
    SummarizeResponse
)

from app.services.summarize_service import (
    summarize_text
)

router = APIRouter(
    prefix="/summarize",
    tags=["Summarize"]
)


@router.post(
    "",
    response_model=SummarizeResponse
)
def summarize(
    request: SummarizeRequest
):
    result = summarize_text(request.text)

    return SummarizeResponse(
        summary=result
    )