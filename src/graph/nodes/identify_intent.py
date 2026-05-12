from ...logger import logger
from ..state import GraphState


def identify_intent(state: GraphState) -> dict:
    logger.info("Identify intent")
    messages = state.get("messages", [])
    input_text = ""
    try:
        if messages:
            last_message = messages[-1]
            input_text = str(last_message.content)

        input_lower = input_text.lower()
        command = "unknown"

        if "upper" in input_lower:
            command = "uppercase"
        elif "lower" in input_lower:
            command = "lowercase"
        logger.info(f"Command identified: {command}")
        return {
            **state,
            "command": command,
            "output": input_text,
            "action_success": True,
        }
    except Exception as error:
        logger.error("Error identifying intent", exc_info=True)
        return {**state, "action_success": False, "action_error": str(error)}
