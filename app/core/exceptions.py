"""
Custom exceptions for the Travel Planner application.

This module defines specific exceptions for better error handling and debugging.
"""


class TravelPlannerError(Exception):
    """Base exception for Travel Planner application."""

    def __init__(self, message: str, original_error: Exception | None = None):
        self.message = message
        self.original_error = original_error
        super().__init__(self.message)

    def __str__(self) -> str:
        if self.original_error:
            return f"{self.message}: {self.original_error}"
        return self.message


class LLMError(TravelPlannerError):
    """Exception raised when LLM operations fail."""

    pass


class LLMProviderNotFoundError(LLMError):
    """Exception raised when specified LLM provider is not found."""

    pass


class LLMInvocationError(LLMError):
    """Exception raised when LLM invocation fails."""

    pass


class ConfigurationError(TravelPlannerError):
    """Exception raised for configuration-related errors."""

    pass


class MissingAPIKeyError(ConfigurationError):
    """Exception raised when required API key is missing."""

    pass


class ItineraryGenerationError(TravelPlannerError):
    """Exception raised when itinerary generation fails."""

    pass


class ValidationError(TravelPlannerError):
    """Exception raised for validation errors."""

    pass
