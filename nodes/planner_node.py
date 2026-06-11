from tools.llm import llm
from schemas.itinerary import Itinerary

def planner_node(state):

    structured_llm = llm.with_structured_output(
        Itinerary
    )

    prompt = f"""
    Create a {state['days']} day itinerary
    for {state['destination']}.

    Attractions:

    {state['attractions']}

    Rules:
    - Morning, afternoon, evening
    - No duplicate places
    - Balanced schedule
    """

    result = structured_llm.invoke(prompt)

    return {
        "itinerary": result.model_dump()
    }