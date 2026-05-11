from ..state import GraphState


def upper_case_node(state: GraphState) -> GraphState:
    responseText = state.get("output", "").upper()

    return {**state, "output": responseText}
