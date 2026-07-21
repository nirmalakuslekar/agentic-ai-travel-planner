from dotenv import load_dotenv
from metrics import llm_counter
from langsmith import traceable
load_dotenv()
from langchain_groq import ChatGroq
import os
import json
import re
from logger import logger
from fault_tolerance import retry
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"
)


@traceable(name="Planner Agent")
@retry(max_attempts=3, delay=2)
def planner_node(state):
    logger.info(
    f"Planner started. Query={state['user_query']}"
    )
    prompt = f"""
    You are a travel planner.
    Return ONLY valid JSON.
    Rules:
        - City names must use their official spelling.
        - Preserve spaces in city names (e.g. "Navi Mumbai", "New York", "Los Angeles").
        - Do not abbreviate city names.
    If budget is not provided, use null.

    If interests are not provided, return an empty list.
    No explanation.
    No markdown.

    Schema:
    {{
    "city": "string",
    "days": number,
    "budget": number,
    "interests": ["string"]
    }}

    User:
    {state["user_query"]}
    """
    llm_counter.add(1) 
    response = llm.invoke(prompt)

    content = response.content.strip()

    # 🔥 extract JSON safely using regex
    match = re.search(r"\{.*\}", content, re.DOTALL)

    if not match:
        raise ValueError(f"No JSON found in: {content}")

    json_str = match.group()

    data = json.loads(json_str)
    
    return {
    "city": data.get("city", ""),
    "days": data.get("days", 3),
    "budget": data.get("budget"),
    "interests": data.get(
        "interests",
        ["Food", "Culture", "History"]
    )
}