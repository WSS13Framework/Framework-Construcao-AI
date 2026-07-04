"""Agente: combina um provider de LLM com um template de prompt opcional."""

from typing import Optional

from framework_ai.prompts.template import PromptTemplate
from framework_ai.providers.base import BaseProvider
from framework_ai.utils.logging import get_logger

logger = get_logger(__name__)


class Agent:
    """Orquestra a formatacao do prompt e a chamada ao provider.

    Args:
        provider: instancia de um `BaseProvider`.
        template: template de prompt opcional. Se ausente, a entrada do
            usuario e enviada diretamente ao provider.
    """

    def __init__(
        self,
        provider: BaseProvider,
        template: Optional[PromptTemplate] = None,
    ) -> None:
        self.provider = provider
        self.template = template

    def run(self, user_input: str) -> str:
        """Formata a entrada (se houver template) e chama o provider."""
        if self.template is not None:
            prompt = self.template.format(input=user_input)
        else:
            prompt = user_input
        logger.debug("Enviando prompt ao provider: %s", prompt)
        return self.provider.generate(prompt)
