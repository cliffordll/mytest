"""Custom exceptions and global exception handlers."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.schemas import ErrorResponse


class ValidationException(Exception):
    """Raised when request data fails business validation."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


async def validation_exception_handler(
    request: Request, exc: ValidationException
) -> JSONResponse:
    """Handle ValidationException as a 422 response."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=ErrorResponse(detail=exc.message).model_dump(),
    )


async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    """Handle ValueError as a 400 response."""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=ErrorResponse(detail=str(exc)).model_dump(),
    )


async def generic_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    """Catch-all handler for unexpected server errors."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=ErrorResponse(detail="Internal server error.").model_dump(),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Attach all exception handlers to the FastAPI application."""
    app.add_exception_handler(ValidationException, validation_exception_handler)
    app.add_exception_handler(ValueError, value_error_handler)
    app.add_exception_handler(Exception, generic_exception_handler)
