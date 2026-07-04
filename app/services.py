"""Business logic services."""

from functools import lru_cache


class HelloService:
    """Service responsible for building greeting messages."""

    def greet(self, name: str = "World") -> str:
        """Return a greeting for the given name."""
        return f"Hello, {name}!"


@lru_cache(maxsize=1)
def get_hello_service() -> HelloService:
    """Return a singleton HelloService instance."""
    return HelloService()
