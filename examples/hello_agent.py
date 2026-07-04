"""Exemplo minimo: um Agent usando o EchoProvider (offline)."""

import os
import sys

# Permite rodar o exemplo sem instalar o pacote, apontando para o layout src.
sys.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"),
)

from framework_ai import Agent, EchoProvider, PromptTemplate  # noqa: E402


def main() -> None:
    template = PromptTemplate("Usuario disse: {input}")
    agent = Agent(provider=EchoProvider(), template=template)
    resultado = agent.run("Ola, mundo")
    print(resultado)


if __name__ == "__main__":
    main()
