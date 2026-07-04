"""Hello API router implementing the existing greeting contract."""

from fastapi import APIRouter, Query

from app.dependencies import HelloServiceDep
from app.exceptions import ValidationException
from app.schemas import HelloRequest, HelloResponse

router = APIRouter(prefix="/hello", tags=["hello"])


@router.get("", response_model=HelloResponse)
def say_hello(
    service: HelloServiceDep,
    name: str = Query(default="World", min_length=1, max_length=100),
) -> HelloResponse:
    """Return a greeting for the optional query `name`."""
    if name.strip() != name:
        raise ValidationException("Name must not have leading or trailing whitespace.")
    return HelloResponse(message=service.greet(name))


@router.post("", response_model=HelloResponse)
def greet_somebody(service: HelloServiceDep, request: HelloRequest) -> HelloResponse:
    """Return a greeting for the JSON request body `name`."""
    if request.name.strip() != request.name:
        raise ValidationException("Name must not have leading or trailing whitespace.")
    return HelloResponse(message=service.greet(request.name))
