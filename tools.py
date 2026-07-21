import os
import requests
from logger import logger
from metrics import weather_counter, attraction_counter
from langsmith import traceable
from fault_tolerance import retry

@traceable(name="Weather Tool")
@retry(max_attempts=3, delay=2)
def get_weather(city: str) -> str:
    logger.info(
    f"Fetching weather for {city}"
)
    api_key = os.getenv(
        "OPENWEATHER_API_KEY"
    )
    weather_counter.add(1)
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={
            "q": city,
            "appid": api_key,
            "units": "metric"
        },
        timeout=15
    )
    logger.info(
    f"Weather API status={response.status_code}"
    )

    if response.status_code != 200:
        return "Weather unavailable"

    data = response.json()

    return (
        f"{data['main']['temp']}°C, "
        f"{data['weather'][0]['description']}"
    )
import os
import requests

def search_attractions(city: str, interests: list[str]) -> str:
    logger.info(
    f"Searching attractions for {city}"
    )
    api_key = os.getenv("FOURSQUARE_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "X-Places-Api-Version": "2025-06-17",
        "Accept": "application/json"
    }

    places_found = []

    for interest in interests:

        query = f"best {interest} in {city}"

        response = requests.get(
            "https://places-api.foursquare.com/places/ask",
            headers=headers,
            params={
                "query": query,
                "location": city   # 🔥 REQUIRED for non-geocoded query
            },
            timeout=15
        )

        print("\n[DEBUG] status_code:", response.status_code)
        print("[DEBUG] raw response:", response.text[:500])

        if response.status_code != 200:
            continue

        data = response.json()

        results = data.get("results", [])

        for r in results:
            place = r.get("place", {})
            name = place.get("name")
            if name:
                places_found.append(name)

    print("\n[DEBUG] FINAL places_found:", places_found)
    logger.info(
    f"Found {len(places_found)} attractions"
    )
    if not places_found:
        return "No attractions found"

    return "\n".join(places_found)

@traceable(name="OSM Attraction Search")
@retry(max_attempts=3, delay=2)
def search_attractions_osm(city: str, interests: list[str]) -> str:
    import requests

    places_found = []

    for interest in interests:

        query = f"{interest} in {city}"
        attraction_counter.add(1)
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": query,
                "format": "json",
                "limit": 5
            },
            headers={
                "User-Agent": "agentic-ai-project"
            },
            timeout=15
        )

        if response.status_code != 200:
            continue

        data = response.json()

        for item in data:
            name = item.get("display_name")
            if name:
                places_found.append(name)

    if not places_found:
        return "No attractions found (OSM)"

    return "\n".join(places_found[:10])

@traceable(name="Stay Recommendation")
@retry(max_attempts=3, delay=2)
def recommend_area_to_stay(
    city: str,
    interests: list[str]
) -> str:

    mapping = {
        "anime": "Akihabara",
        "food": "Shinjuku",
        "nightlife": "Shibuya",
        "shopping": "Ginza",
        "nature": "Ueno"
    }

    areas = []

    for interest in interests:

        area = mapping.get(
            interest.lower()
        )

        if area:
            areas.append(area)

    if not areas:
        return f"Central area of {city}"

    return ", ".join(
        sorted(set(areas))
    )

@traceable(name="Budget Tool")
@retry(max_attempts=3, delay=2)
def estimate_budget(
    city: str,
    days: int,
    budget: int | None
) -> str:

    estimated_cost = (
        days * 8000 +
        days * 3000 +
        days * 1500
    )

    if budget is None:
        return (
            f"Estimated Cost: ₹{estimated_cost}\n"
            "Budget: Not provided\n"
            "Within Budget: Unknown"
        )

    return (
        f"Estimated Cost: ₹{estimated_cost}\n"
        f"Budget: ₹{budget}\n"
        f"Within Budget: {estimated_cost <= budget}"
    )