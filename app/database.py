import os
from functools import lru_cache

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, make_url

load_dotenv()


def prediction_logging_enabled() -> bool:
    value = os.getenv("PREDICTION_LOGGING", "true").strip().lower()

    if value not in {"true", "false"}:
        raise ValueError("PREDICTION_LOGGING must be true or false")

    return value == "true"


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    database_url = os.getenv(
        "DATABASE_URL",
        "postgresql://localhost:5432/p5_ml_api",
    )

    url = make_url(database_url)

    if url.drivername in {"postgres", "postgresql"}:
        url = url.set(drivername="postgresql+psycopg2")

    return create_engine(url, pool_pre_ping=True)
