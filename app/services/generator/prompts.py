"""Prompt templates for the Travel Planner application."""

from langchain_core.prompts import PromptTemplate

SYSTEM_CONTEXT = """You are an expert travel planner with extensive knowledge of 
destinations worldwide. You create personalized, practical, and memorable travel 
itineraries based on travelers' preferences and interests."""

ITINERARY_TEMPLATE = """Based on the following travel request, create a detailed 
day-by-day itinerary:

**Destination:** {city}
**Duration:** {days} days
**Traveler Interests:** {interests}

Please provide:
1. A day-by-day breakdown with specific activities
2. Recommended times for each activity
3. Brief descriptions of why each place is worth visiting
4. Practical tips (best times to visit, what to bring, etc.)

Format the response in a clear, easy-to-follow structure using markdown.
"""

itinerary_prompt_template = PromptTemplate(
    template=f"{SYSTEM_CONTEXT}\n\n{ITINERARY_TEMPLATE}",
    input_variables=["days", "city", "interests"],
)