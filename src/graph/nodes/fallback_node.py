from langchain_core.messages import AIMessage

from ..state import GraphState


def fallback_node(state: GraphState) -> dict:
    message = "Unknown command. Try 'make this uppercase' or 'convert to lowercase'"

    fallback_message = str(AIMessage(content=message).content)

    return {
        "output": fallback_message,
    }
