from langgraph.graph import StateGraph
from langgraph.graph import END

from graph.state import TripState

from nodes.research_node import research_node
from nodes.attraction_node import attraction_node
from nodes.planner_node import planner_node
from nodes.review_node import review_node


builder = StateGraph(TripState)

builder.add_node(
    "research",
    research_node
)

builder.add_node(
    "attractions",
    attraction_node
)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "review",
    review_node
)

builder.set_entry_point(
    "research"
)

builder.add_edge(
    "research",
    "attractions"
)

builder.add_edge(
    "attractions",
    "planner"
)

builder.add_edge(
    "planner",
    "review"
)

builder.add_edge(
    "review",
    END
)

graph = builder.compile()