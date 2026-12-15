import pytest

from app.database import get_engine, prediction_logging_enabled


@pytest.mark.parametrize(
    "value, expected",
    [("true", True), ("false", False)],
)
def test_logging_configuration(monkeypatch, value, expected):
    monkeypatch.setenv("PREDICTION_LOGGING", value)
    assert prediction_logging_enabled() is expected


def test_logging_enabled_by_default(monkeypatch):
    monkeypatch.delenv("PREDICTION_LOGGING", raising=False)
    assert prediction_logging_enabled() is True


def test_invalid_logging_configuration(monkeypatch):
    monkeypatch.setenv("PREDICTION_LOGGING", "invalid")

    with pytest.raises(ValueError):
        prediction_logging_enabled()


def test_postgresql_driver(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://localhost:5432/p5_ml_api",
    )

    get_engine.cache_clear()

    try:
        engine = get_engine()
        assert engine.url.drivername == "postgresql+psycopg2"
        engine.dispose()
    finally:
        get_engine.cache_clear()


def test_prediction_without_database(
    client, valid_prediction_payload, monkeypatch
):
    monkeypatch.setenv("PREDICTION_LOGGING", "false")

    def unexpected_database_call(*args, **kwargs):
        pytest.fail("Database logging should be disabled")

    monkeypatch.setattr(
        "app.main.save_prediction_request",
        unexpected_database_call,
    )

    monkeypatch.setattr(
        "app.main.save_prediction_response",
        unexpected_database_call,
    )

    response = client.post(
        "/predict",
        json=valid_prediction_payload,
    )

    assert response.status_code == 200
    assert response.json()["prediction"] in (0, 1)


def test_prediction_with_database_logging(
    client, valid_prediction_payload, monkeypatch
):
    monkeypatch.setenv("PREDICTION_LOGGING", "true")
    calls = []

    def save_request(input_data):
        calls.append("request")
        return 123

    def save_response(request_id, output_data):
        assert request_id == 123
        calls.append("response")
        return 456

    monkeypatch.setattr(
        "app.main.save_prediction_request", save_request
    )

    monkeypatch.setattr(
        "app.main.save_prediction_response", save_response
    )

    response = client.post(
        "/predict",
        json=valid_prediction_payload,
    )

    assert response.status_code == 200
    assert calls == ["request", "response"]
