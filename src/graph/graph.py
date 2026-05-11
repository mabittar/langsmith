from langgraph.graph import END, START, StateGraph

from .nodes.chat_response_node import chat_response_node
from .nodes.fallback_node import fallback_node
from .nodes.identify_intent import identify_intent
from .nodes.lower_case_node import lower_case_node
from .nodes.upper_case_node import upper_case_node
from .state import GraphState


# 1. Roteador de Condicional
def route_intent(state: GraphState) -> str:
    """Função que decide para qual nó ir baseado no comando."""
    command = state.get("command", "unknown")
    if command == "uppercase":
        return "uppercase"
    elif command == "lowercase":
        return "lowercase"
    return "fallback"


# 2. Construção do Grafo
def build_graph(temperature: float = 0.7):
    workflow = StateGraph(GraphState)

    # Adicionando os nós
    workflow.add_node("identifyIntent", identify_intent)
    workflow.add_node("chatResponse", chat_response_node)

    workflow.add_node("uppercase", upper_case_node)
    workflow.add_node("lowercase", lower_case_node)
    workflow.add_node("fallback", fallback_node)

    # Definindo fluxo
    workflow.add_edge(START, "identifyIntent")

    # Arestas condicionais
    workflow.add_conditional_edges(
        "identifyIntent",
        route_intent,
        {
            "uppercase": "uppercase",
            "lowercase": "lowercase",
            "fallback": "fallback",
        },
    )

    # Fluxos de saída dos comandos para o chatResponse
    workflow.add_edge("uppercase", "chatResponse")
    workflow.add_edge("lowercase", "chatResponse")
    workflow.add_edge("fallback", "chatResponse")

    # Finalização
    workflow.add_edge("chatResponse", END)

    return workflow.compile()


# Instância exportável
graph = build_graph()
