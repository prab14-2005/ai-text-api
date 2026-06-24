from pydantic import BaseModel, Field

class TranslateRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Text to translate"
    )

    target_language: str = Field(
        ...,
        min_length=2,
        description="Target language"
    )

class TranslateResponse(BaseModel):
    translated_text: str