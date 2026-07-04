"""Framework-Construcao-AI: framework modular em Python para construir solucoes de IA."""

from framework_ai.core.agent import Agent
from framework_ai.core.config import Config
from framework_ai.core.pipeline import Pipeline
from framework_ai.prompts.template import PromptTemplate
from framework_ai.providers.base import BaseProvider
from framework_ai.providers.echo import EchoProvider

__version__ = "0.1.0"

__all__ = [
    "Agent",
    "Config",
    "Pipeline",
    "PromptTemplate",
    "BaseProvider",
    "EchoProvider",
    "__version__",
]
