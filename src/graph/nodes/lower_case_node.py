from ..state import GraphState


def lower_case_node(state: GraphState) -> GraphState:
    responseText = state.get("output", "").lower()
    return {**state, "output": responseText}
