"""Factory for creating LLM client instances."""

from enum import Enum
from typing import Any

from app.core.exceptions import LLMProviderNotFoundError
from app.services.llm.base import BaseLLMClient
from app.services.llm.providers import (
    AnthropicClient,
    GeminiClient,
    OllamaClient,
    OpenAIClient,
)


class LLMProvider(str, Enum):
    """Supported LLM providers."""

    GEMINI = "gemini"
    OPENAI = "openai"
    OLLAMA = "ollama"
    ANTHROPIC = "anthropic"


class LLMFactory:
    """Factory to create LLM client instances based on provider.

    This factory implements the Factory pattern for creating LLM clients.
    It supports registration of new providers at runtime.

    Example:
        >>> client = LLMFactory.create(provider="gemini")
        >>> response = client.invoke("Hello!")
    """

    _registry: dict[LLMProvider, type[BaseLLMClient]] = {
        LLMProvider.GEMINI: GeminiClient,
        LLMProvider.OPENAI: OpenAIClient,
        LLMProvider.OLLAMA: OllamaClient,
        LLMProvider.ANTHROPIC: AnthropicClient,
    }

    @classmethod
    def register(
        cls, provider: LLMProvider, client_class: type[BaseLLMClient]
    ) -> None:
        """Register a new LLM provider and its client class.

        Args:
            provider: The provider enum value.
            client_class: The client class to register.
        """
        cls._registry[provider] = client_class

    @classmethod
    def get_available_providers(cls) -> list[str]:
        """Get list of available provider names.

        Returns:
            List of available provider names.
        """
        return [p.value for p in cls._registry.keys()]

    @classmethod
    def create(
        cls,
        provider: LLMProvider | str | None = None,
        model_name: str | None = None,
        **kwargs: Any,
    ) -> BaseLLMClient:
        """Create an LLM client instance for the specified provider.

        Args:
            provider: The LLM provider to use. Defaults to settings value.
            model_name: The model name to use. Defaults to settings value.
            **kwargs: Additional configuration for the client.

        Returns:
            Configured LLM client instance.

        Raises:
            LLMProviderNotFoundError: If the provider is not found.
        """
        from app.core.settings import settings

        # Use settings defaults if not specified
        if provider is None:
            provider = settings.llm_provider

        if model_name is None:
            model_name = settings.llm_model_name

        # Merge settings into kwargs for temperature, max_tokens, etc.
        kwargs.setdefault("temperature", settings.llm_temperature)
        if settings.llm_max_tokens:
            kwargs.setdefault("max_tokens", settings.llm_max_tokens)

        # Convert string to enum if needed
        if isinstance(provider, str):
            try:
                provider = LLMProvider(provider.lower())
            except ValueError:
                available = cls.get_available_providers()
                raise LLMProviderNotFoundError(
                    f"Unsupported LLM provider: '{provider}'. "
                    f"Available providers: {', '.join(available)}"
                )

        # Get client class from registry
        client_class = cls._registry.get(provider)
        if client_class is None:
            available = cls.get_available_providers()
            raise LLMProviderNotFoundError(
                f"Unknown LLM provider: '{provider}'. "
                f"Available providers: {', '.join(available)}"
            )

        return client_class(model_name=model_name, **kwargs)