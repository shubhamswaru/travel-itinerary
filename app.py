import streamlit as st

from graph.workflow import graph

st.title("AI Travel Planner")

destination = st.text_input(
    "Enter Destination"
)

days = st.number_input(
    "Number of Days",
    min_value=1,
    max_value=14,
    value=3
)

if st.button("Generate Itinerary"):

    result = graph.invoke({
        "destination": destination,
        "days": days
    })

    itinerary = result["itinerary"]["itinerary"]

    for day in itinerary:

        st.divider()

        st.subheader(
            f" Day {day['day']}"
        )

        st.markdown("### Morning")

        for activity in day["morning"]:
            st.write(f"• {activity}")

        st.markdown("### Afternoon")

        for activity in day["afternoon"]:
            st.write(f"• {activity}")

        st.markdown("### Evening")

        for activity in day["evening"]:
            st.write(f"• {activity}")