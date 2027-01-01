import json
from datetime import datetime, timezone

import httpx
import pytest

import src.weather_client as weather_module

from src.weather_client import WeatherClient, WeatherServiceError


def test_retry_after_server_errors(monkeypatch):

    responses = [
        httpx.Response(
            500,
            request=httpx.Request("GET", "https://example.com")
        ),
        httpx.Response(
            500,
            request=httpx.Request("GET", "https://example.com")
        ),
        httpx.Response(
            200,
            json={"temperature": 22},
            request=httpx.Request("GET", "https://example.com")
        ),
    ]

    calls = []

    def mock_get(*args, **kwargs):
        calls.append(1)
        return responses.pop(0)

    monkeypatch.setattr(weather_module.httpx, "get", mock_get)
    monkeypatch.setattr(weather_module.time, "sleep", lambda seconds: None)

    client = WeatherClient()

    result = client._request_json(
        "https://example.com",
        {}
    )

    assert result == {"temperature": 22}
    assert len(calls) == 3


def test_no_retry_on_404(monkeypatch):

    calls = []

    def mock_get(*args, **kwargs):
        calls.append(1)

        return httpx.Response(
            404,
            request=httpx.Request("GET", "https://example.com")
        )

    monkeypatch.setattr(weather_module.httpx, "get", mock_get)

    client = WeatherClient()

    with pytest.raises(WeatherServiceError, match="404"):
        client._request_json(
            "https://example.com",
            {}
        )

    assert len(calls) == 1


def test_fresh_cache_without_request(tmp_path, monkeypatch):

    cache_file = tmp_path / "cache.json"

    cache_data = {
        "tehran": {
            "city": "Tehran",
            "temperature": 18.5,
            "saved_at": datetime.now(timezone.utc).isoformat()
        }
    }

    with open(cache_file, "w", encoding="utf-8") as file:
        json.dump(cache_data, file)

    monkeypatch.setattr(
        weather_module,
        "CACHE_FILE",
        cache_file
    )

    def mock_get(*args, **kwargs):
        pytest.fail("Internet request should not be made")

    monkeypatch.setattr(weather_module.httpx, "get", mock_get)

    client = WeatherClient()

    result = client.get_temperature("Tehran")

    assert result == 18.5