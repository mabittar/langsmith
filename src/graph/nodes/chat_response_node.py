from langchain_core.messages import AIMessage

from ..state import GraphState


def chat_response_node(state: GraphState) -> GraphState:
    responseText = state.get("output", "")
    aiMessage = AIMessage(content=responseText)

    return {**state, "messages": [aiMessage]}
