from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider

metrics.set_meter_provider(
    MeterProvider()
)

meter = metrics.get_meter("travel-agent")

trip_counter = meter.create_counter(
    "trip_requests",
    description="Number of trip requests"
)

llm_counter = meter.create_counter(
    "llm_calls",
    description="Number of LLM calls"
)

weather_counter = meter.create_counter(
    "weather_api_calls",
    description="Weather API calls"
)

attraction_counter = meter.create_counter(
    "attraction_search_calls",
    description="Attraction searches"
)