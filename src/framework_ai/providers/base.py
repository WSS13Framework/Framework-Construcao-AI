"""Interface abstrata para providers de LLM."""

from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Contrato que todo provider de LLM deve implementar."""

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """Gera uma resposta a partir do prompt fornecido.

        Args:
            prompt: texto de entrada ja formatado.
            **kwargs: parametros extras especificos do provider.

        Returns:
            A resposta gerada pelo modelo.
        """
        raise NotImplementedError
