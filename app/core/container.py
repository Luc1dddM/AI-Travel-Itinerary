"""Dependency Injection Container.

Provides centralized access to services and dependencies.
"""

from typing import TYPE_CHECKING

from app.core.logger import get_logger
from app.services.llm.factory import LLMFactory, LLMProvider

if TYPE_CHECKING:
    from app.services.llm.base import BaseLLMClient


class Container:
    """Simple DI Container using Singleton pattern for shared resources.

    This container provides lazy-loaded access to application services,
    ensuring that expensive resources like LLM clients are only created
    when needed and shared across the application.

    Example:
        >>> container = Container()
        >>> llm = container.llm_client
        >>> logger = container.get_logger("my_module")
    """

    _instance: "Container | None" = None

    def __new__(cls) -> "Container":
        """Create or return the singleton instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        """Initialize the container (only runs once due to singleton)."""
        if self._initialized:
            return
        self._llm_client: "BaseLLMClient | None" = None
        self._initialized = True

    @property
    def llm_client(self) -> "BaseLLMClient":
        """Lazy-loaded default LLM client using Factory pattern.

        Returns:
            The configured LLM client instance.
        """
        if self._llm_client is None:
            self._llm_client = LLMFactory.create()
        return self._llm_client

    def get_llm(
        self,
        provider: LLMProvider | str | None = None,
        model_name: str | None = None,
        **kwargs,
    ) -> "BaseLLMClient":
        """Get an LLM client with specific configuration.

        Args:
            provider: The LLM provider to use.
            model_name: The model name to use.
            **kwargs: Additional configuration for the client.

        Returns:
            Configured LLM client instance.
        """
        return LLMFactory.create(provider=provider, model_name=model_name, **kwargs)

    @staticmethod
    def get_logger(name: str):
        """Get a logger instance.

        Args:
            name: Name for the logger.

        Returns:
            Configured logger instance.
        """
        return get_logger(name)

    def reset(self) -> None:
        """Reset the container state (useful for testing)."""
        self._llm_client = None


# Global container instance (Singleton)
container = Container()


def get_llm() -> "BaseLLMClient":
    """Get the default LLM client.

    Returns:
        The default LLM client instance.
    """
    return container.llm_client


def get_logger_instance(name: str):
    """Get a logger instance.

    Args:
        name: Name for the logger.

    Returns:
        Configured logger instance.
    """
    return container.get_logger(name)


