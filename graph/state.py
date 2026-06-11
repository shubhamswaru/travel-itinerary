from typing import TypedDict

class TripState(TypedDict):
    destination: str
    days: int

    research_data: str
    attractions: list

    itinerary: dict