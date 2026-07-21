from typing import TypedDict, List


class TravelState(TypedDict, total=False):
    user_query: str

    city: str
    days: int
    budget: int
    interests: List[str]

    weather: str
    attractions: str
    stay_area: str
    budget_estimate: str

    final_itinerary: str