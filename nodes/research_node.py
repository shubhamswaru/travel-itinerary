from tools.search_tool import search_destination

def research_node(state):

    data = search_destination(
        state["destination"]
    )

    return {
        "research_data": data
    }