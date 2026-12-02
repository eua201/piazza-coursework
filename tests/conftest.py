# Adapted from class-4/solutions/auth-api/tests/conftest.py
# https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/solutions/auth-api/tests/conftest.py
#Changes:  fixtures give each test a fresh temporary file database and a controllable clock.
#References:
# - https://fastapi.tiangolo.com/tutorial/testing/#using-testclient (Accessed 1 Dec 2026) - Gain general underestanding of function.
# - https://medium.com/@apekshagangurde08/monkeypatch-in-pytest-ebf95492d834 (Accessed 2 Dec 2026) - inspired test for time.
import os,tempfile

# Set a test-only secret before importing application/security.
os.environ["JWT_SECRET"] = "test-only-secret-not-for-deployment-123456789"
# Uses DATABASE_PATH for a temp database, drop/recreate for isolation, added clock fixture and auth helper

os.environ["DATABASE_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")

import pytest
from fastapi.testclient import TestClient
from app.database import Base,engine    
from app.main import app                    
from datetime import datetime

START_TIME = datetime(2026, 12, 1, 12, 0)                  

@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    with TestClient(app) as test_client: 
        yield test_client

class Clock:
    def __init__(self,start):
        self.now = start

@pytest.fixture()
def clock(monkeypatch):
    holder = Clock (START_TIME)

    def fake_utc_now():
        return holder.now

    for target in ("app.models.utc_now","app.routers.posts.utc_now","app.routers.topics.utc_now"):
        monkeypatch.setattr(target, fake_utc_now)
    return holder
 

#-----Helpers--------
def register_and_login(client, email="alice@example.com", password="Passw0rd!"):

    r = client.post("/auth/register", json={"email": email, "password": password})
    assert r.status_code == 201, r.text
    r = client.post("/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}