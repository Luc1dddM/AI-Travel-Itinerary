"""LLM provider implementations."""

from typing import Any

from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.exceptions import LLMInvocationError
from app.services.llm.base import BaseLLMClient


class GeminiClient(BaseLLMClient):
    """Google Gemini LLM client implementation.

    Capabilities:
        - invoke(): Standard text generation

    Example:
        >>> client = GeminiClient(model_name="gemini-2.5-flash")
        >>> response = client.invoke("Hello!")
    """

    def __init__(self, model_name: str, **kwargs: Any) -> None:
        """Initialize the Gemini client.

        Args:
            model_name: Name of the Gemini model to use.
            **kwargs: Additional configuration (temperature, max_tokens).
        """
        super().__init__(model_name, **kwargs)
        self.temperature = kwargs.get("temperature", 0.7)
        self.max_tokens = kwargs.get("max_tokens")

    def _initialize_client(self) -> ChatGoogleGenerativeAI:
        """Initialize the Gemini LLM client."""
        return ChatGoogleGenerativeAI(
            model=self.model_name,
            temperature=self.temperature,
            max_output_tokens=self.max_tokens,
        )

    def invoke(self, prompt: str, **kwargs: Any) -> Any:
        """Invoke the Gemini LLM with the given prompt.

        Args:
            prompt: The input prompt.
            **kwargs: Additional invocation parameters.

        Returns:
            The LLM response.

        Raises:
            LLMInvocationError: If invocation fails.
        """
        try:
            return self.client.invoke(prompt, **kwargs)
        except Exception as e:
            self._handle_invocation_error(e, prompt)

class OpenAIClient(BaseLLMClient):
    """OpenAI LLM client implementation.

    Requires: pip install langchain-openai

    Capabilities:
        - invoke(): Standard text generation
        - count_tokens(): Count tokens in text
        - invoke_stream(): Streaming responses
        - create_embedding(): Generate text embeddings

    Example:
        >>> client = OpenAIClient(model_name="gpt-4o-mini")
        >>> response = client.invoke("Hello!")
    """

    def __init__(self, model_name: str = "gpt-4o-mini", **kwargs: Any) -> None:
        """Initialize the OpenAI client.

        Args:
            model_name: Name of the OpenAI model to use.
            **kwargs: Additional configuration (temperature, max_tokens).
        """
        super().__init__(model_name, **kwargs)
        self.temperature = kwargs.get("temperature", 0.7)
        self.max_tokens = kwargs.get("max_tokens")
        self._embedding_client: Any = None

    def _initialize_client(self) -> Any:
        """Initialize the OpenAI LLM client."""
        try:
            from langchain_openai import ChatOpenAI

            return ChatOpenAI(
                model=self.model_name,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
            )
        except ImportError:
            raise ImportError(
                "langchain-openai is required for OpenAI provider. "
                "Install it with: pip install langchain-openai"
            )

    def invoke(self, prompt: str, **kwargs: Any) -> Any:
        """Invoke the OpenAI LLM with the given prompt.

        Args:
            prompt: The input prompt.
            **kwargs: Additional invocation parameters.

        Returns:
            The LLM response.

        Raises:
            LLMInvocationError: If invocation fails.
        """
        try:
            return self.client.invoke(prompt, **kwargs)
        except Exception as e:
            self._handle_invocation_error(e, prompt)


class OllamaClient(BaseLLMClient):
    """Ollama local LLM client implementation.

    Requires: pip install langchain-ollama

    Capabilities:
        - invoke(): Standard text generation
        - invoke_stream(): Streaming responses

    Example:
        >>> client = OllamaClient(model_name="llama3.2")
        >>> response = client.invoke("Hello!")
    """

    def __init__(self, model_name: str = "llama3.2", **kwargs: Any) -> None:
        """Initialize the Ollama client.

        Args:
            model_name: Name of the Ollama model to use.
            **kwargs: Additional configuration (base_url).
        """
        super().__init__(model_name, **kwargs)
        self.base_url = kwargs.get("base_url", "http://localhost:11434")

    def _initialize_client(self) -> Any:
        """Initialize the Ollama LLM client."""
        try:
            from langchain_ollama import ChatOllama

            return ChatOllama(
                model=self.model_name,
                base_url=self.base_url,
            )
        except ImportError:
            raise ImportError(
                "langchain-ollama is required for Ollama provider. "
                "Install it with: pip install langchain-ollama"
            )

    def invoke(self, prompt: str, **kwargs: Any) -> Any:
        """Invoke the Ollama LLM with the given prompt.

        Args:
            prompt: The input prompt.
            **kwargs: Additional invocation parameters.

        Returns:
            The LLM response.

        Raises:
            LLMInvocationError: If invocation fails.
        """
        try:
            return self.client.invoke(prompt, **kwargs)
        except Exception as e:
            self._handle_invocation_error(e, prompt)

class AnthropicClient(BaseLLMClient):
    """Anthropic Claude LLM client implementation.

    Requires: pip install langchain-anthropic

    Capabilities:
        - invoke(): Standard text generation
        - count_tokens(): Count tokens in text
        - invoke_stream(): Streaming responses

    Example:
        >>> client = AnthropicClient(model_name="claude-3-5-sonnet-20241022")
        >>> response = client.invoke("Hello!")
    """

    def __init__(
        self, model_name: str = "claude-3-5-sonnet-20241022", **kwargs: Any
    ) -> None:
        """Initialize the Anthropic client.

        Args:
            model_name: Name of the Claude model to use.
            **kwargs: Additional configuration (temperature, max_tokens).
        """
        super().__init__(model_name, **kwargs)
        self.temperature = kwargs.get("temperature", 0.7)
        self.max_tokens = kwargs.get("max_tokens", 4096)

    def _initialize_client(self) -> Any:
        """Initialize the Anthropic LLM client."""
        try:
            from langchain_anthropic import ChatAnthropic

            return ChatAnthropic(
                model=self.model_name,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
            )
        except ImportError:
            raise ImportError(
                "langchain-anthropic is required for Anthropic provider. "
                "Install it with: pip install langchain-anthropic"
            )

    def invoke(self, prompt: str, **kwargs: Any) -> Any:
        """Invoke the Anthropic LLM with the given prompt.

        Args:
            prompt: The input prompt.
            **kwargs: Additional invocation parameters.

        Returns:
            The LLM response.

        Raises:
            LLMInvocationError: If invocation fails.
        """
        try:
            return self.client.invoke(prompt, **kwargs)
        except Exception as e:
            self._handle_invocation_error(e, prompt)
