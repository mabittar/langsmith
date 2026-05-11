from langchain_core.messages import BaseMessage

from ..state import GraphState


def identify_intent(state: GraphState) -> GraphState:
    state["command"] = "unknown"

    input = state["messages"][-1] or None
    if input and isinstance(input, BaseMessage):
        content = input.content.lower()
        if content in ["uppercase", "lowercase"]:
            state["command"] = content
        else:
            state["command"] = "fallback"

    return state
