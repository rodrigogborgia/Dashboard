import structlog

def get_logger(name: str):
    """Retorna un logger estructurado y limpio"""
    return structlog.get_logger(name)