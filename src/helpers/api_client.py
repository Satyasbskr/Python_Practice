from __future__ import annotations

from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class ApiClient:
    def __init__(
        self,
        base_url: str,
        timeout: int = 30,
        retries: int = 3,
        backoff_factor: float = 0.3,
        pool_connections: int = 20,
        pool_maxsize: int = 20,
        default_headers: dict[str, str] | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

        if default_headers:
            self.session.headers.update(default_headers)

        retry_policy = Retry(
            total=retries,
            connect=retries,
            read=retries,
            status=retries,
            backoff_factor=backoff_factor,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset({"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}),
        )
        adapter = HTTPAdapter(
            max_retries=retry_policy,
            pool_connections=pool_connections,
            pool_maxsize=pool_maxsize,
        )
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def _build_url(self, endpoint: str) -> str:
        endpoint = endpoint.strip()
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def _request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        kwargs.setdefault("timeout", self.timeout)
        response = self.session.request(method=method, url=self._build_url(endpoint), **kwargs)
        return response

    def get(self, endpoint: str, params: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> requests.Response:
        return self._request("GET", endpoint, params=params, headers=headers)

    def post(
        self,
        endpoint: str,
        data: Any = None,
        json: Any = None,
        headers: dict[str, str] | None = None,
    ) -> requests.Response:
        return self._request("POST", endpoint, data=data, json=json, headers=headers)

    def put(
        self,
        endpoint: str,
        data: Any = None,
        json: Any = None,
        headers: dict[str, str] | None = None,
    ) -> requests.Response:
        return self._request("PUT", endpoint, data=data, json=json, headers=headers)

    def patch(
        self,
        endpoint: str,
        data: Any = None,
        json: Any = None,
        headers: dict[str, str] | None = None,
    ) -> requests.Response:
        return self._request("PATCH", endpoint, data=data, json=json, headers=headers)

    def delete(self, endpoint: str, headers: dict[str, str] | None = None) -> requests.Response:
        return self._request("DELETE", endpoint, headers=headers)

    def close(self) -> None:
        self.session.close()