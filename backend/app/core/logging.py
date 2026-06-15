import logging


def configure_logging() -> None:
    """Set a small default logging format for local development."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
