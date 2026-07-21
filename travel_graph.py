from dotenv import load_dotenv

load_dotenv()

from langgraph.graph import (
    StateGraph,
    END
)

from state import TravelState

from planner_agent import planner_node
from itinerary_agent import itinerary_node

from tools import (
    get_weather,
    search_attractions_osm,
    recommend_area_to_stay,
    estimate_budget
)


# -----------------------------
# TOOL NODES
# -----------------------------


def weather_node(state: TravelState):

    weather = get_weather(
        state["city"]
    )

    return {
        "weather": weather
    }

def attractions_node(state: TravelState):

    attractions = search_attractions_osm(
        state["city"],
        state["interests"]
    )

    return {
        "attractions": attractions
    }

def stay_node(state: TravelState):

    stay_area = recommend_area_to_stay(
        state["city"],
        state["interests"]
    )

    return {
        "stay_area": stay_area
    }


def budget_node(state: TravelState):

    budget_estimate = estimate_budget(
        state["city"],
        state["days"],
        state["budget"]
    )

    return {
        "budget_estimate": budget_estimate
    }


# -----------------------------
# GRAPH DEFINITION
# -----------------------------


graph = StateGraph(
    TravelState
)


# -----------------------------
# REGISTER NODES
# -----------------------------


graph.add_node(
    "planner",
    planner_node
)

graph.add_node(
    "weather",
    weather_node
)

graph.add_node(
    "attractions",
    attractions_node
)

graph.add_node(
    "stay",
    stay_node
)

graph.add_node(
    "budget",
    budget_node
)

graph.add_node(
    "itinerary",
    itinerary_node
)


# -----------------------------
# ENTRY POINT
# -----------------------------


graph.set_entry_point(
    "planner"
)

# -----------------------------
# FLOW
# -----------------------------

# Planner runs first
graph.add_edge(
    "planner",
    "weather"
)

graph.add_edge(
    "planner",
    "attractions"
)

graph.add_edge(
    "planner",
    "stay"
)

graph.add_edge(
    "planner",
    "budget"
)

# LangGraph waits until ALL four nodes finish
graph.add_edge(
    "weather",
    "itinerary"
)

graph.add_edge(
    "attractions",
    "itinerary"
)

graph.add_edge(
    "stay",
    "itinerary"
)

graph.add_edge(
    "budget",
    "itinerary"
)

graph.add_edge(
    "itinerary",
    END
)

# -----------------------------
# COMPILE GRAPH
# -----------------------------


travel_graph = graph.compile()