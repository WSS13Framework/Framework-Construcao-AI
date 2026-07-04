"""Pipeline: encadeia varios passos (callables ou agentes)."""

from typing import Any, Callable, List

from framework_ai.utils.logging import get_logger

logger = get_logger(__name__)


class Pipeline:
    """Encadeia uma lista de passos, passando a saida de um para o proximo.

    Cada passo pode ser qualquer callable de um argumento, incluindo um
    `Agent` (via o metodo `run`). Se o passo tiver um metodo `run`, ele sera
    usado; caso contrario, o proprio passo sera chamado.
    """

    def __init__(self, steps: List[Callable[[Any], Any]]) -> None:
        self.steps = steps

    def run(self, data: Any) -> Any:
        """Executa os passos em sequencia, encadeando os resultados."""
        result = data
        for index, step in enumerate(self.steps):
            logger.debug("Executando passo %d: %r", index, step)
            if hasattr(step, "run"):
                result = step.run(result)
            else:
                result = step(result)
        return result
