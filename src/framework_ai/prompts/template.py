"""Template de prompt baseado em str.format."""


class PromptTemplate:
    """Template simples que usa `str.format` para preencher variaveis.

    Exemplo:
        >>> t = PromptTemplate("Ola, {input}!")
        >>> t.format(input="mundo")
        'Ola, mundo!'
    """

    def __init__(self, template: str) -> None:
        self.template = template

    def format(self, **kwargs) -> str:
        """Preenche o template com os valores informados."""
        return self.template.format(**kwargs)
