import logging
import sys

from app.core.config import get_settings


def setup_logging() -> None:
    """Configure root logging once, driven by settings.log_level."""
    level = getattr(logging, get_settings().log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
