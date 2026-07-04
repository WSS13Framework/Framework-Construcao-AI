"""Testes de fumaca (smoke tests) do framework."""

import framework_ai
from framework_ai import Agent, EchoProvider, Pipeline, PromptTemplate


def test_importa_pacote():
    """O pacote deve importar e expor uma versao."""
    assert hasattr(framework_ai, "__version__")


def test_agent_com_echo_e_template():
    """Um Agent com EchoProvider deve devolver a entrada ecoada."""
    template = PromptTemplate("Pergunta: {input}")
    agent = Agent(provider=EchoProvider(), template=template)
    resultado = agent.run("teste")
    assert "teste" in resultado
    assert resultado.startswith("[echo]")


def test_agent_sem_template():
    """Sem template, a entrada vai direta ao provider."""
    agent = Agent(provider=EchoProvider())
    resultado = agent.run("ola")
    assert resultado == "[echo] ola"


def test_prompt_template_format():
    """PromptTemplate.format deve preencher as variaveis."""
    template = PromptTemplate("Ola, {nome}!")
    assert template.format(nome="mundo") == "Ola, mundo!"


def test_pipeline_encadeia_passos():
    """Pipeline deve passar a saida de um passo para o proximo."""
    pipeline = Pipeline(
        steps=[
            lambda x: x + 1,
            lambda x: x * 2,
        ]
    )
    assert pipeline.run(3) == 8


def test_pipeline_com_agente():
    """Pipeline deve suportar objetos com metodo run (como Agent)."""
    agent = Agent(provider=EchoProvider())
    pipeline = Pipeline(steps=[agent, lambda x: x.upper()])
    resultado = pipeline.run("oi")
    assert resultado == "[ECHO] OI"
