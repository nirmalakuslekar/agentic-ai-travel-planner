from fastapi import FastAPI
from travel_graph import travel_graph
from guardrails import validate_query
from pydantic import BaseModel
from logger import logger
from metrics import trip_counter

class TripRequest(BaseModel):
    query: str

app = FastAPI()
@app.post("/plan-trip")
def plan_trip(payload: TripRequest):

    query = payload.query
    logger.info(
    f"Trip request received: {query}"
    )
    trip_counter.add(1) 
    validate_query(query)
    
    result = travel_graph.invoke(
        {
            "user_query": query
        }
    )
    logger.info(
    "Trip generation completed"
    )
    return {
        "itinerary":
        result["final_itinerary"]
    }