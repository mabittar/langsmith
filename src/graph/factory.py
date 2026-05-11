from . import nodes  # noqa: F401
from .graph import build_graph


def get_graph():
    return build_graph()


graph = get_graph()
