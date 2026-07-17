import os
import pytest

from src.helpers.api_client import ApiClient


@pytest.fixture(scope="session")
def api_client():
    base_url = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    timeout = int(os.getenv("API_TIMEOUT", "30"))
    retries = int(os.getenv("API_RETRIES", "3"))
    backoff_factor = float(os.getenv("API_BACKOFF_FACTOR", "0.3"))
    client = ApiClient(
        base_url=base_url,
        timeout=timeout,
        retries=retries,
        backoff_factor=backoff_factor,
        default_headers={"Accept": "application/json"},
    )
    yield client
    client.close()