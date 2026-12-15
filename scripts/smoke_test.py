from http.client import RemoteDisconnected
"""Smoke tests for the P5 machine learning API."""

import argparse
import json
import math
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def request_json(base_url, path, payload=None):
    """Send an HTTP request and decode its JSON response."""

    body = None

    if payload is not None:
        body = json.dumps(payload).encode("utf-8")

    request = Request(
        url=f"{base_url.rstrip('/')}{path}",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST" if payload is not None else "GET",
    )

    with urlopen(request, timeout=30) as response:
        return response.status, json.loads(
            response.read().decode("utf-8")
        )


def require(condition, message):
    """Raise an explicit error when a smoke test fails."""

    if not condition:
        raise RuntimeError(message)


def wait_for_api(base_url, timeout):
    """Wait until the API becomes available."""

    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        try:
            status, data = request_json(base_url, "/health")

            if status == 200 and data.get("status") == "ok":
                print("[PASS] API health check")
                return data

        except (URLError, TimeoutError, ValueError, RemoteDisconnected, ConnectionError):
            pass

        print("[WAIT] API is not ready yet")
        time.sleep(5)

    raise RuntimeError("API did not become available in time")


def check_model_info(base_url):
    """Validate the deployed model metadata."""

    status, data = request_json(base_url, "/model-info")

    require(status == 200, "Model information unavailable")

    require(
        data.get("model_name") == "attrition-random-forest",
        "Unexpected model name",
    )

    require(
        data.get("model_type") == "RandomForestClassifier",
        "Unexpected model type",
    )

    require(
        len(data.get("input_features", [])) == 30,
        "Unexpected number of model features",
    )

    require(
        bool(data.get("model_version")),
        "Missing model version",
    )

    print("[PASS] Model information")
    print(f"       Model: {data['model_name']}")
    print(f"       Version: {data['model_version']}")
    print(f"       Features: {len(data['input_features'])}")

    return data


def get_prediction_payload(base_url):
    """Retrieve the synthetic example from the OpenAPI schema."""

    status, schema = request_json(base_url, "/openapi.json")

    require(status == 200, "OpenAPI schema unavailable")

    payload = (
        schema.get("components", {})
        .get("schemas", {})
        .get("PredictionInput", {})
        .get("example")
    )

    require(
        isinstance(payload, dict) and bool(payload),
        "PredictionInput example is missing",
    )

    payload = payload.copy()

    # Do not associate smoke tests with a real employee ID.
    payload.pop("employee_id", None)

    print("[PASS] OpenAPI prediction example")

    return payload


def check_prediction(base_url, model_info, payload):
    """Run a real inference and validate the response."""

    status, data = request_json(
        base_url,
        "/predict",
        payload,
    )

    require(status == 200, "Prediction request failed")

    prediction = data.get("prediction")
    probability = data.get("probability_leave")
    label = data.get("prediction_label")

    require(
        type(prediction) is int and prediction in (0, 1),
        "Invalid prediction class",
    )

    require(
        type(probability) in (int, float)
        and math.isfinite(probability)
        and 0 <= probability <= 1,
        "Invalid prediction probability",
    )

    expected_prediction = int(probability >= 0.5)
    expected_label = "leave" if expected_prediction else "stay"

    require(
        prediction == expected_prediction,
        "Prediction threshold inconsistency",
    )

    require(
        label == expected_label,
        "Prediction label inconsistency",
    )

    require(
        data.get("model_name") == model_info["model_name"],
        "Prediction model name mismatch",
    )

    require(
        data.get("model_version") == model_info["model_version"],
        "Prediction model version mismatch",
    )

    print("[PASS] Real machine learning inference")
    print(f"       Prediction: {prediction}")
    print(f"       Label: {label}")
    print(f"       Probability: {probability:.6f}")


def check_invalid_prediction(base_url, payload):
    """Verify that invalid business inputs are rejected."""

    invalid_payload = payload.copy()
    invalid_payload["augementation_salaire_precedente"] = 150

    try:
        request_json(
            base_url,
            "/predict",
            invalid_payload,
        )

    except HTTPError as error:
        require(
            error.code == 422,
            f"Expected HTTP 422, received {error.code}",
        )

        print("[PASS] Invalid payload correctly rejected")
        return

    raise RuntimeError("Invalid prediction payload was accepted")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--base-url",
        default="http://localhost:7860",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=180,
    )

    parser.add_argument(
        "--read-only",
        action="store_true",
        help="Skip POST requests and prediction logging",
    )

    args = parser.parse_args()

    print(f"Testing API: {args.base_url}")

    health = wait_for_api(
        args.base_url,
        args.timeout,
    )

    model_info = check_model_info(args.base_url)

    require(
        health.get("version") == model_info["model_version"],
        "Unexpected API/model version mismatch",
    )

    payload = get_prediction_payload(args.base_url)

    if not args.read_only:
        check_prediction(
            args.base_url,
            model_info,
            payload,
        )

        check_invalid_prediction(
            args.base_url,
            payload,
        )
    else:
        print("[SKIP] Prediction tests: read-only mode")

    print("\nALL SELECTED SMOKE TESTS PASSED")


if __name__ == "__main__":
    main()