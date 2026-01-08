"""Travel planning service."""

from langchain_core.messages import AIMessage, HumanMessage

from app.core.container import get_logger_instance
from app.core.exceptions import ItineraryGenerationError, ValidationError
from app.services.generator.itinerary_generator import ItineraryGenerator


class TravelPlanner:
    """Service for planning travel itineraries.

    This class orchestrates the travel planning process by collecting
    user inputs and coordinating with the ItineraryGenerator.

    Attributes:
        city: Destination city for the trip.
        days: Number of days for the trip.
        interests: List of traveler interests.
        itinerary: Generated itinerary content.
        messages: Conversation history.

    Example:
        >>> planner = TravelPlanner(generator=ItineraryGenerator())
        >>> planner.set_city("Paris")
        >>> planner.set_days(5)
        >>> planner.set_interests("art, food, history")
        >>> itinerary = planner.create_itinerary()
    """

    def __init__(self, generator: ItineraryGenerator | None = None) -> None:
        """Initialize the travel planner.

        Args:
            generator: ItineraryGenerator instance. Creates new one if None.
        """
        self.logger = get_logger_instance(self.__class__.__name__)
        self.generator = generator or ItineraryGenerator()
        self.messages: list[HumanMessage | AIMessage] = []
        self.city: str = ""
        self.interests: list[str] = []
        self.days: int = 0
        self.itinerary: str = ""

        self.logger.info("TravelPlanner initialized")

    def set_days(self, days: int) -> None:
        """Set the number of days for the trip.

        Args:
            days: Number of days (must be positive).

        Raises:
            ValidationError: If days is not valid.
        """
        if days <= 0:
            raise ValidationError("Days must be a positive integer")

        self.days = days
        self.messages.append(HumanMessage(content=str(days)))
        self.logger.info(f"Days set to {days}")

    def set_city(self, city: str) -> None:
        """Set the destination city.

        Args:
            city: Name of the destination city.

        Raises:
            ValidationError: If city is empty.
        """
        if not city or not city.strip():
            raise ValidationError("City cannot be empty")

        self.city = city.strip()
        self.messages.append(HumanMessage(content=self.city))
        self.logger.info(f"City set to {self.city}")

    def set_interests(self, interests_str: str) -> None:
        """Set traveler interests from comma-separated string.

        Args:
            interests_str: Comma-separated list of interests.

        Raises:
            ValidationError: If interests string is empty.
        """
        if not interests_str or not interests_str.strip():
            raise ValidationError("Interests cannot be empty")

        self.interests = [i.strip() for i in interests_str.split(",") if i.strip()]
        if not self.interests:
            raise ValidationError("At least one interest is required")

        self.messages.append(HumanMessage(content=interests_str))
        self.logger.info(f"Interests set: {self.interests}")

    def _validate_inputs(self) -> None:
        """Validate that all required inputs are set.

        Raises:
            ValidationError: If any required input is missing.
        """
        errors = []
        if not self.city:
            errors.append("City is not set")
        if self.days <= 0:
            errors.append("Days is not set or invalid")
        if not self.interests:
            errors.append("Interests are not set")

        if errors:
            raise ValidationError(f"Missing required inputs: {', '.join(errors)}")

    def create_itinerary(self) -> str:
        """Generate the travel itinerary.

        Returns:
            Generated itinerary as formatted string.

        Raises:
            ValidationError: If required inputs are missing.
            ItineraryGenerationError: If generation fails.
        """
        self._validate_inputs()

        self.logger.info(
            f"Generating {self.days}-day itinerary for {self.city} "
            f"with interests: {self.interests}"
        )

        try:
            itinerary = self.generator.generate_itinerary(
                days=self.days,
                destination=self.city,
                interests=self.interests,
            )
            self.itinerary = itinerary
            self.messages.append(AIMessage(content=itinerary))
            self.logger.info("Itinerary generated successfully")
            return itinerary

        except ItineraryGenerationError:
            raise
        except Exception as e:
            self.logger.error(f"Error creating itinerary: {e}")
            raise ItineraryGenerationError(
                "Failed to create itinerary",
                original_error=e,
            )