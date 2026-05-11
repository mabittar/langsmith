from . import nodes  # noqa: F401
from .graph import build_graph


def get_graph(temperature: float = 0.7):
    return build_graph(temperature=temperature)


graph = get_graph()
