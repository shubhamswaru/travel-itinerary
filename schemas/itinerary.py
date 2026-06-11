from pydantic import BaseModel

class DayPlan(BaseModel):
    day: int

    morning: list[str]

    afternoon: list[str]

    evening: list[str]


class Itinerary(BaseModel):
    itinerary: list[DayPlan]