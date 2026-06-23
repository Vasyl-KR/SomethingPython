import requests

from tests.core.helpers.log import Log


class ApiClient:
    def __init__(self, base_url: str):
        self._base_url = base_url.rstrip("/") + "/"
        self._session = requests.Session()
        self._session.headers.update({"Accept": "application/json"})

    def get(self, endpoint: str) -> dict:
        url = self._base_url + endpoint
        Log.info(f"GET {url}")
        response = self._session.get(url)
        Log.info(f"Response: {response.status_code}")
        response.raise_for_status()
        return response.json()

    def post(self, endpoint: str, payload: dict) -> dict:
        url = self._base_url + endpoint
        Log.info(f"POST {url} body={payload}")
        response = self._session.post(url, json=payload)
        Log.info(f"Response: {response.status_code}")
        response.raise_for_status()
        return response.json()

    def put(self, endpoint: str, payload: dict) -> dict:
        url = self._base_url + endpoint
        Log.info(f"PUT {url} body={payload}")
        response = self._session.put(url, json=payload)
        Log.info(f"Response: {response.status_code}")
        response.raise_for_status()
        return response.json()

    def delete(self, endpoint: str) -> requests.Response:
        url = self._base_url + endpoint
        Log.info(f"DELETE {url}")
        response = self._session.delete(url)
        Log.info(f"Response: {response.status_code}")
        response.raise_for_status()
        return response

    def add_header(self, name: str, value: str) -> None:
        self._session.headers.update({name: value})

    def close(self) -> None:
        self._session.close()
