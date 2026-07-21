import streamlit as st

from guardrails import validate_query
from travel_graph import travel_graph


st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Agentic AI Travel Planner")
st.write(
    "Plan personalized trips using LangGraph, Groq, OpenWeather and OpenStreetMap."
)

query = st.text_area(
    "Describe your trip",
    placeholder="Example: Plan a 5-day trip to Japan with a budget of ₹150000. I love food and temples."
)

if st.button("Generate Itinerary"):

    if not query.strip():
        st.warning("Please enter a travel request.")
        st.stop()

    try:

        validate_query(query)

        with st.spinner("Planning your trip..."):

            result = travel_graph.invoke(
                {
                    "user_query": query
                }
            )

        st.success("Trip Generated!")

        st.markdown(result["final_itinerary"])

    except Exception as e:

        st.error(str(e))