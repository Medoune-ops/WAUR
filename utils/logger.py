import logging
import sys
from rich.logging import RichHandler
from rich.console import Console

# Rich Console for pretty output
console = Console()

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, console=console)]
    )

def get_agent_logger(name: str):
    return logging.getLogger(f"WAUR.{name}")

def log_agent_reasoning(agent_name: str, reasoning: str):
    logger = get_agent_logger(agent_name)
    logger.info(f"[REASONING] {reasoning}")
