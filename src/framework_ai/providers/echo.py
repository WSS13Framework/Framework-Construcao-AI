"""Provider dummy que ecoa a entrada. Util para testes offline."""

from framework_ai.providers.base import BaseProvider


class EchoProvider(BaseProvider):
    """Provider sem dependencias que apenas devolve o prompt recebido.

    Serve para rodar exemplos e testes sem acesso a um LLM real.
    """

    def generate(self, prompt: str, **kwargs) -> str:
        """Retorna o prompt prefixado com '[echo]'."""
        return f"[echo] {prompt}"
