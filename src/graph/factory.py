from ..logger import logger
from . import nodes  # noqa: F401
from .graph import build_graph


class GraphProcessor:
    def __init__(self, log=None):
        self.logger = log or logger
        self._graph = build_graph()

    def get_graph(self):
        return self._graph
