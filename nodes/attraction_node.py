from tools.llm import llm
from schemas.attractions import Attractions

def attraction_node(state):

    structured_llm = llm.with_structured_output(
        Attractions
    )

    prompt = f"""
    Extract tourist attractions from:

    {state['research_data']}
    """

    result = structured_llm.invoke(prompt)

    return {
        "attractions": result.attractions
    }