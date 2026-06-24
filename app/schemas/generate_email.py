from pydantic import BaseModel, Field

class GenerateEmailRequest(BaseModel):
    purpose: str = Field(
        ...,
        min_length=5,
        description="Purpose of the email"
    )

    tone: str = Field(
        ...,
        min_length=3,
        description="Email tone"
    )

    recipient: str = Field(
        ...,
        min_length=2,
        description="Recipient name or role"
    )

class GenerateEmailResponse(BaseModel):
    email: str