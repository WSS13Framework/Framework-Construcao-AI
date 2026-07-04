"""Helper de logging baseado na biblioteca padrao."""

import logging


def get_logger(name: str) -> logging.Logger:
    """Retorna um logger configurado para o nome informado.

    Garante que haja ao menos um handler para evitar mensagens de
    'No handlers could be found'.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
