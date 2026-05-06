import logging
import sys

def setup_logging():
    ##Silence noisy third-party loggers
    for noisy in [
        "chromsdb",
        "chromadb.telemetry",
        "posthog",
        "httpx",
        "httpcore",
        "urllib3",
        "sentence_transformers"
    ]:
        logging.getLogger(noisy).setLevel(logging.WARNING)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )

def get_logger(name:str)->logging.Logger:
    return logging.getLogger(name)