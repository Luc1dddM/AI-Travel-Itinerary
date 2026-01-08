"""Itinerary generation service using LLM."""

from app.core.container import get_llm, get_logger_instance
from app.core.exceptions import ItineraryGenerationError, LLMInvocationError
from app.services.generator.prompts import itinerary_prompt_template


class ItineraryGenerator:
    """Service for generating travel itineraries using LLM.

    This class handles the interaction with the LLM to generate
    personalized travel itineraries based on user preferences.

    Example:
        >>> generator = ItineraryGenerator()
        >>> itinerary = generator.generate_itinerary(
        ...     days=3,
        ...     destination="Tokyo",
        ...     interests=["food", "culture"]
        ... )
    """

    def __init__(self) -> None:
        """Initialize the itinerary generator."""
        self.llm = get_llm()
        self.logger = get_logger_instance(self.__class__.__name__)

    def generate_itinerary(
        self,
        days: int,
        destination: str,
        interests: list[str],
    ) -> str:
        """Generate a travel itinerary.

        Args:
            days: Number of days for the trip.
            destination: The destination city.
            interests: List of traveler interests.

        Returns:
            Generated itinerary as a formatted string.

        Raises:
            ItineraryGenerationError: If generation fails.
        """
        self.logger.info(
            f"Generating {days}-day itinerary for {destination} "
            f"with interests: {interests}"
        )

        try:
            prompt = itinerary_prompt_template.format(
                days=days,
                city=destination,
                interests=", ".join(interests),
            )
            response = self.llm.invoke(prompt)
            itinerary = response.content

            self.logger.info(f"Successfully generated itinerary for {destination}")
            return itinerary

        except LLMInvocationError as e:
            self.logger.error(f"LLM invocation failed: {e}")
            raise ItineraryGenerationError(
                f"Failed to generate itinerary for {destination}",
                original_error=e,
            )
        except Exception as e:
            self.logger.error(f"Unexpected error generating itinerary: {e}")
            raise ItineraryGenerationError(
                f"Unexpected error generating itinerary for {destination}",
                original_error=e,
            )