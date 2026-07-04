"""FastAPI dependency injection providers."""

from typing import Annotated

from fastapi import Depends

from app.services import HelloService, get_hello_service


HelloServiceDep = Annotated[HelloService, Depends(get_hello_service)]
"""Injectable dependency that resolves to the shared HelloService."""
