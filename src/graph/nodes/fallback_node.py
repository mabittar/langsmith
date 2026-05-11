from langchain_core.messages import AIMessage

from ...logger import logger
from ..state import GraphState


def fallback_node(state: GraphState) -> dict:
    logger.info("Fallback node")
    message = "Unknown command. Try 'make this uppercase' or 'convert to lowercase'"
    try:
        fallback_message = str(AIMessage(content=message).content)

        return {
            **state,
            "output": fallback_message,
            "action_success": True,
        }
    except Exception as error:
        logger.error("Error in fallback node", exc_info=True)
        return {**state, "action_success": False, "action_error": str(error)}
