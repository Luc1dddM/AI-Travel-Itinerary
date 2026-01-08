"""Base class for LLM client implementations."""

from abc import ABC, abstractmethod
from typing import Any

from app.core.exceptions import LLMInvocationError


class BaseLLMClient(ABC):
    """Abstract base class for LLM implementations.

    All LLM providers (Gemini, OpenAI, etc.) must inherit from this
    and implement the required methods.

    Attributes:
        model_name: Name of the LLM model to use.

    Example:
        >>> client = GeminiClient(model_name="gemini-2.5-flash")
        >>> response = client.invoke("Hello, world!")
    """

    def __init__(self, model_name: str, **kwargs: Any) -> None:
        """Initialize the LLM client.

        Args:
            model_name: Name of the model to use.
            **kwargs: Additional configuration options.
        """
        self.model_name = model_name
        self._client: Any = None
        self._kwargs = kwargs

    @abstractmethod
    def _initialize_client(self) -> Any:
        """Initialize the underlying LLM client.

        Returns:
            The initialized LLM client instance.

        Raises:
            ImportError: If required dependencies are not installed.
        """
        pass

    @abstractmethod
    def invoke(self, prompt: str, **kwargs: Any) -> Any:
        """Invoke the LLM with the given prompt.

        Args:
            prompt: The input prompt to send to the LLM.
            **kwargs: Additional parameters for the invocation.

        Returns:
            The LLM response.

        Raises:
            LLMInvocationError: If the invocation fails.
        """
        pass

    def get_model_name(self) -> str:
        """Get the name of the LLM model.

        Returns:
            The model name string.
        """
        return self.model_name

    @property
    def client(self) -> Any:
        """Lazy-load and return the initialized LLM client.

        Returns:
            The initialized LLM client instance.
        """
        if self._client is None:
            self._client = self._initialize_client()
        return self._client

    def _handle_invocation_error(self, error: Exception, prompt: str) -> None:
        """Handle errors during LLM invocation.

        Args:
            error: The exception that occurred.
            prompt: The prompt that caused the error.

        Raises:
            LLMInvocationError: Always raised with context.
        """
        raise LLMInvocationError(
            f"Failed to invoke {self.model_name}",
            original_error=error,
        )

