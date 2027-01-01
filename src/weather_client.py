import httpx
import logging
import time
import json

from pathlib import Path
from datetime import datetime, timezone, timedelta


BASE_DIR = Path(__file__).resolve().parent.parent

CACHE_FILE = BASE_DIR / "cache.json"
LOG_FILE = BASE_DIR / "app.log"

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class WeatherServiceError(Exception):
    pass


class WeatherClient:

    def __init__(self, timeout=5, max_retries=3):
        self.timeout = timeout
        self.max_retries = max_retries

    def get_temperature(self, city):

        if not isinstance(city, str) or not city.strip():
            raise ValueError("City name must be a non-empty string.")

        city_key = city.strip().casefold()

        cached_data = self._read_cache(city_key)

        if cached_data is not None:
            logging.info("Weather data loaded from cache: %s", city)
            return cached_data["temperature"]

        logging.info("Requesting weather for %s", city)

        location_data = self._request_json(
            GEOCODING_URL,
            {
                "name": city.strip(),
                "count": 1,
                "language": "en",
                "format": "json",
            },
        )

        locations = location_data.get("results", [])

        if not locations:
            raise WeatherServiceError(
                f"City not found: {city}"
            )

        location = locations[0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        weather_data = self._request_json(
            WEATHER_URL,
            {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m",
            },
        )

        temperature = weather_data["current"]["temperature_2m"]

        result = {
            "city": city_name,
            "temperature": temperature,
        }

        try:
            self._save_cache(city_key, result)

        except OSError as error:
            logging.error("Could not save cache: %s", error)

        return temperature

    def _request_json(self, url, params):

        for attempt in range(1, self.max_retries + 1):

            try:
                response = httpx.get(
                    url,
                    params=params,
                    timeout=self.timeout,
                )

                response.raise_for_status()

                return response.json()

            except httpx.HTTPStatusError as error:

                status_code = error.response.status_code

                if status_code < 500:
                    logging.error(
                        "Non-retryable HTTP error: %s",
                        status_code,
                    )

                    raise WeatherServiceError(
                        f"API HTTP error: {status_code}"
                    ) from error

                logging.warning(
                    "Server error %s on attempt %s/%s",
                    status_code,
                    attempt,
                    self.max_retries,
                )

            except httpx.TransportError as error:

                logging.warning(
                    "Connection error on attempt %s/%s: %s",
                    attempt,
                    self.max_retries,
                    type(error).__name__,
                )

            if attempt < self.max_retries:
                time.sleep(1)

        raise WeatherServiceError(
            f"Weather service unavailable after "
            f"{self.max_retries} attempts."
        )

    def _read_cache(self, city_key):

        if not CACHE_FILE.exists():
            return None

        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as file:
                cache = json.load(file)

            cached_data = cache.get(city_key)

            if cached_data is None:
                return None

            saved_at = datetime.fromisoformat(
                cached_data["saved_at"]
            )

            now = datetime.now(timezone.utc)

            age = now - saved_at

            if timedelta(0) <= age < timedelta(minutes=5):
                return cached_data

        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            logging.warning("Invalid cache file")

        return None

    def _save_cache(self, city_key, result):

        cache = {}

        if CACHE_FILE.exists():
            try:
                with open(CACHE_FILE, "r", encoding="utf-8") as file:
                    cache = json.load(file)

                if not isinstance(cache, dict):
                    cache = {}

            except (OSError, ValueError):
                logging.warning("Could not read old cache")
                cache = {}

        cache[city_key] = {
            "city": result["city"],
            "temperature": result["temperature"],
            "saved_at": datetime.now(timezone.utc).isoformat(),
        }

        with open(CACHE_FILE, "w", encoding="utf-8") as file:
            json.dump(cache, file, indent=4)


if __name__ == "__main__":

    client = WeatherClient()

    city = input("Enter city name: ")

    try:
        temperature = client.get_temperature(city)

        print(f"Current temperature in {city}: {temperature} °C")

    except WeatherServiceError as error:
        print(f"Weather service error: {error}")

    except (ValueError, KeyError, TypeError) as error:
        print(f"Application error: {error}")