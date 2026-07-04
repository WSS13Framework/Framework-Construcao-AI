# Checklist do projeto

Acompanhamento do setup e do roadmap do **Framework-Construcao-AI**.

## Setup inicial

- [x] Criar repositorio Git
- [x] Definir estrutura de pastas (layout `src`)
- [x] Escrever README com logica e arquitetura
- [x] Configurar `.gitignore`
- [x] Definir `requirements.txt`
- [x] Configurar empacotamento (`pyproject.toml`)
- [x] Testes basicos de fumaca (smoke tests)
- [x] Exemplo executavel (`examples/hello_agent.py`)

## Nucleo (core)

- [x] Classe `Config` com valores padrao
- [x] Classe `Agent` (provider + template)
- [x] Classe `Pipeline` para encadear passos
- [ ] Suporte a memoria/estado entre execucoes
- [ ] Tratamento de erros e retentativas
- [ ] Execucao assincrona

## Providers

- [x] Interface abstrata `BaseProvider`
- [x] `EchoProvider` para testes offline
- [ ] Provider para OpenAI
- [ ] Provider para Anthropic
- [ ] Suporte a streaming de respostas
- [ ] Cache de respostas

## Prompts

- [x] `PromptTemplate` baseado em `str.format`
- [ ] Carregar templates de arquivos
- [ ] Biblioteca de templates prontos
- [ ] Validacao de variaveis obrigatorias

## Qualidade (CI, lint, testes)

- [ ] Pipeline de CI (GitHub Actions)
- [ ] Configurar linter (ruff/flake8)
- [ ] Configurar formatador (black)
- [ ] Cobertura de testes
- [ ] Checagem de tipos (mypy)

## Documentacao

- [ ] Guia de contribuicao (CONTRIBUTING)
- [ ] Documentacao de API
- [ ] Mais exemplos de uso
- [ ] Publicar site de documentacao
