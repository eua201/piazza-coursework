#References:
# - https://www.compilenrun.com/docs/framework/fastapi/fastapi-testing/fastapi-integration-testing/ (Accessed 2 Dec 2026) Gave me a sense of what testing a text based site e.g. a blog could look like.
from datetime import timedelta
import pytest

from tests.conftest import  register_and_login

pytestmark = pytest.mark.api

def test_piazza_scenario (client, clock):
    #TC01-TC02
    olga = register_and_login(client, "olga@example.com")
    nick = register_and_login(client, "nick@example.com")
    mary = register_and_login(client, "mary@example.com")
    nestor = register_and_login(client, "nestor@example.com")

    #TC03
    r = client.get("/posts")
    assert r.status_code ==401

    #TC04-TC06
    expires_at = (clock.now + timedelta(days=3)).isoformat() + "Z"
    post_ids ={}
    for name, headers in (("olga", olga),("nick", nick),("mary",mary)):
        r = client.post("/posts", json={
            "title": f"{name} Tech post",
            "body": f"Body from {name}",
            "expires_at": expires_at,
            "topics": ["Tech"],
        }, headers = headers)
        assert r.status_code == 201, r.text
        post_ids[name] =r.json()["id"]
        
    #TC07
    r = client.get("/posts?topic=Tech", headers=nestor)
    assert r.status_code == 200
    posts = r.json()
    assert len (posts) == 3
    assert {p["id"] for p in posts }== set(post_ids.values())
    for p in posts:
        assert p["likes"] == 0
        assert p["dislikes"] == 0
        assert p["comments"] == []

    