from ..state import GraphState


def identify_intent(state: GraphState) -> dict:
    messages = state.get("messages", [])
    input_text = ""

    if messages:
        last_message = messages[-1]
        input_text = str(last_message.content)

    input_lower = input_text.lower()
    command = "unknown"

    if "upper" in input_lower:
        command = "uppercase"
    elif "lower" in input_lower:
        command = "lowercase"

    return {**state, "command": command, "output": input_text}
