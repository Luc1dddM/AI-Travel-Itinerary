"""Application settings and configuration management."""

from pathlib import Path
from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Default models for each provider
PROVIDER_MODEL_MAP: dict[str, str] = {
    "gemini": "gemini-2.5-flash",
    "openai": "gpt-4o-mini",
    "anthropic": "claude-3-5-sonnet-20241022",
    "ollama": "llama3.2",
}

LLMProviderType = Literal["gemini", "openai", "anthropic", "ollama"]


class Settings(BaseSettings):
    """Application settings loaded from environment variables.

    Attributes:
        google_api_key: API key for Google Gemini.
        openai_api_key: API key for OpenAI.
        anthropic_api_key: API key for Anthropic Claude.
        llm_provider: The LLM provider to use.
        llm_model_name: The model name to use.
        llm_temperature: Temperature for LLM responses.
        llm_max_tokens: Maximum tokens for LLM responses.
    """

    # API Keys
    google_api_key: str | None = Field(default=None, validation_alias="GOOGLE_API_KEY")
    openai_api_key: str | None = Field(default=None, validation_alias="OPENAI_API_KEY")
    anthropic_api_key: str | None = Field(
        default=None, validation_alias="ANTHROPIC_API_KEY"
    )

    # LLM Configuration
    llm_provider: LLMProviderType = Field(
        default="gemini", validation_alias="LLM_PROVIDER"
    )
    llm_model_name: str | None = Field(
        default=None, validation_alias="LLM_MODEL_NAME"
    )
    llm_temperature: float = Field(
        default=0.7, validation_alias="LLM_TEMPERATURE", ge=0.0, le=2.0
    )
    llm_max_tokens: int | None = Field(
        default=None, validation_alias="LLM_MAX_TOKENS", gt=0
    )

    # Ollama specific
    ollama_base_url: str = Field(
        default="http://localhost:11434", validation_alias="OLLAMA_BASE_URL"
    )

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[2] / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    @model_validator(mode="after")
    def resolve_model_name(self) -> "Settings":
        """Set default model name based on provider if not specified."""
        if not self.llm_model_name:
            self.llm_model_name = PROVIDER_MODEL_MAP.get(
                self.llm_provider, "gemini-2.5-flash"
            )
        return self

    def get_api_key_for_provider(self, provider: str) -> str | None:
        """Get the API key for a specific provider.

        Args:
            provider: The LLM provider name.

        Returns:
            The API key if available, None otherwise.
        """
        key_map = {
            "gemini": self.google_api_key,
            "openai": self.openai_api_key,
            "anthropic": self.anthropic_api_key,
        }
        return key_map.get(provider)


settings = Settings()