from guardrails import validate_query
import langsmith_config
from travel_graph import (
    travel_graph
)

query = input(
    "\nAsk: "
)

try:

    validate_query(query)

    result = travel_graph.invoke(
        {
            "user_query": query
        }
    )

    print("\n")
    print(
        result["final_itinerary"]
    )

except Exception as e:

    print(
        f"\nBlocked by Guardrails: {e}"
    )