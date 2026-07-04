# Framework-Construcao-AI

Framework modular em Python para construir solucoes de IA. O objetivo e oferecer
blocos reutilizaveis (providers de LLM, templates de prompt, agentes e pipelines)
que possam ser combinados para montar rapidamente aplicacoes de inteligencia
artificial, do prototipo offline ate a integracao com provedores reais.

## Logica do projeto

```
Entrada  ->  Prompt/Template  ->  Provider LLM  ->  Agente/Pipeline  ->  Saida
```

1. **Entrada**: dados fornecidos pelo usuario.
2. **Prompt/Template**: formatacao da entrada em um prompt estruturado.
3. **Provider LLM**: o modelo (ou um dummy offline) que gera a resposta.
4. **Agente/Pipeline**: orquestracao de um ou varios passos.
5. **Saida**: resultado final entregue ao usuario.

## Arquitetura

O codigo vive em `src/framework_ai/` (layout `src`) e esta organizado em modulos:

- **core/**: nucleo do framework.
  - `config.py`: configuracao (`Config`) com valores padrao.
  - `agent.py`: `Agent`, que combina um provider e um template de prompt.
  - `pipeline.py`: `Pipeline`, que encadeia varios passos/agentes.
- **providers/**: integracao com modelos de linguagem.
  - `base.py`: classe abstrata `BaseProvider`.
  - `echo.py`: `EchoProvider`, um provider dummy sem dependencias (ideal para
    testes offline).
- **prompts/**: modelagem de prompts.
  - `template.py`: `PromptTemplate`, baseado em `str.format`.
- **utils/**: utilitarios de apoio.
  - `logging.py`: helper `get_logger`.

## Como comecar

Instale as dependencias de desenvolvimento:

```bash
pip install -r requirements.txt
# ou, instalando o pacote em modo editavel:
pip install -e ".[dev]"
```

Rode o exemplo:

```bash
python examples/hello_agent.py
```

Rode os testes:

```bash
pytest -q
```

## Status

Status: em desenvolvimento inicial.

## Referencias

- Discussao no Slack:
  https://wss13.slack.com/archives/D0B6C83LEH1/p1783162602417769?thread_ts=1783162072.335519&cid=D0B6C83LEH1
