from tools.llm import llm
from schemas.itinerary import Itinerary

def review_node(state):

    structured_llm = llm.with_structured_output(
        Itinerary
    )

    prompt = f"""
    Review this itinerary.

    {state['itinerary']}

    Check:
    - No duplicates
    - Good attraction coverage
    - Logical flow

    Return improved itinerary.
    """

    reviewed = structured_llm.invoke(prompt)

    return {
        "itinerary": reviewed.model_dump()
    }