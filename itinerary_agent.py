from langchain_groq import ChatGroq
from langsmith import traceable
from fault_tolerance import retry
import os

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"
)

@traceable(name="Itinerary Agent")
@retry(max_attempts=3, delay=2)
def itinerary_node(state):

    prompt = f"""
You are an expert travel planner.

Destination:
{state['city']}

Trip Duration:
{state['days']} days

Interests:
{state['interests']}

Weather:
{state['weather']}

Attractions:
{state['attractions']}

Recommended Stay Area:
{state['stay_area']}

Budget Information:
{state['budget_estimate']}

If no budget is provided, do NOT mention overspending.
Instead, simply mention that no budget constraints were supplied and
provide an estimated trip cost.

Generate:

1. Trip Summary
2. Recommended Area To Stay
3. Top Attractions
4. Day-by-Day Itinerary
5. Budget Assessment

Keep it practical and concise.
"""

    response = llm.invoke(prompt)
    from guardrails import validate_output
    validate_output(response.content)
    return {
        "final_itinerary": response.content
    }