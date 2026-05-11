import structlog

structlog.configure(
    processors=[
        # Adiciona o nível do log (ex: info, debug, warning)
        structlog.processors.add_log_level,
        # Adiciona um timestamp em formato ISO legível
        structlog.processors.TimeStamper(fmt="iso"),
        # Renderiza no console com cores e formatação alinhada
        structlog.dev.ConsoleRenderer(),
    ]
)

logger = structlog.get_logger()
