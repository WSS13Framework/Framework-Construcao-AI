"""Configuracao central do framework."""

from dataclasses import dataclass


@dataclass
class Config:
    """Configuracao com valores padrao usados pelo framework.

    Atributos:
        provider: nome do provider de LLM a ser utilizado.
        temperature: aleatoriedade padrao das geracoes.
        max_tokens: numero maximo de tokens na resposta.
        model: nome/identificador do modelo.
    """

    provider: str = "echo"
    temperature: float = 0.7
    max_tokens: int = 512
    model: str = "echo-1"
