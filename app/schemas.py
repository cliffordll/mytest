"""Pydantic request/response models for the API contract."""

from pydantic import BaseModel, Field


class HelloRequest(BaseModel):
    """Request body for personalized greetings."""

    name: str = Field(
        default="World",
        min_length=1,
        max_length=100,
        description="Name to include in the greeting.",
    )


class HelloResponse(BaseModel):
    """Response model containing a greeting message."""

    message: str = Field(..., description="The greeting message.")


class ErrorResponse(BaseModel):
    """Standard error response model."""

    detail: str = Field(..., description="Human-readable error description.")
