"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app.exceptions import register_exception_handlers
from app.routers import hello
from app.schemas import ErrorResponse


def create_app() -> FastAPI:
    """Application factory with route registration and exception handling."""
    app = FastAPI(
        title="Hello World Service",
        description="A FastAPI-based Python server implementation of the greeting API.",
        version="1.0.0",
    )

    register_exception_handlers(app)
    app.include_router(hello.router)

    @app.get("/")
    def root() -> dict[str, str]:
        """Root endpoint returning basic service information."""
        return {"service": "hello-world", "version": "1.0.0"}

    @app.get("/health", response_model=dict[str, str])
    def health() -> dict[str, str]:
        """Health check endpoint."""
        return {"status": "ok"}

    return app


app = create_app()
