from __future__ import annotations

import requests
from typing import Any


class WeatherClient:
    def __init__(self, api_key: str, base_url: str | None = None) -> None:
        self._api_key = api_key
        self._base_url = base_url or 'https://api.openweathermap.org/data/2.5'

    def current_weather(self, city: str, units: str = 'metric') -> dict[str, Any]:
        url = f'{self._base_url}/weather'
        params = {
            'q': city,
            'appid': self._api_key,
            'units': units,
        }
        return self._make_request(url, params)

    def forecast(self, city: str, units: str = 'metric') -> dict[str, Any]:
        url = f'{self._base_url}/forecast'
        params = {
            'q': city,
            'appid': self._api_key,
            'units': units,
        }
        return self._make_request(url, params)

    def _make_request(self, url: str, params: dict[str, str]) -> dict[str, Any]:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
