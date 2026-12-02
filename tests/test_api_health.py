# References:
#https://fastapi.tiangolo.com/tutorial/testing/ (Accessed 2 Dec 2026)
#https://medium.com/@amruthapolu19/pytest-markers-a-complete-beginners-guide-8a807eefd28d (Accessed: 2 December 2026). Understanding pytest markers.
import pytest
from app.security import SECRET_KEY
pytestmark = pytest.mark.api

def test_health_returns_200(client):
    r =client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}