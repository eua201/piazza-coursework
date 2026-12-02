#References:
# - https://www.compilenrun.com/docs/framework/fastapi/fastapi-testing/fastapi-integration-testing/ (Accessed 2 Dec 2026) Gave me a sense of what testing a text based site e.g. a blog could look like.
from datetime import timedelta
import pytest

from tests.conftest import  register_and_login

pytestmark = pytest.mark.api

def test_piazza_scenario (client, clock):
    #TC01-TC02 Olga, Nick, Mary and Nestor register successfully & All four users log in and receive tokens
    olga = register_and_login(client, "olga@example.com")
    nick = register_and_login(client, "nick@example.com")
    mary = register_and_login(client, "mary@example.com")
    nestor = register_and_login(client, "nestor@example.com")

    #TC03 Olga’s request without a token is rejected
    r = client.get("/posts")
    assert r.status_code ==401

    #TC04 Olga creates a Tech post with an expiry timestamp
    #TC05 Nick creates another Tech post
    #TC06 Mary creates another Tech post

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

    #TC07 Tech browsing returns three posts with no initial reactions or comment
    r = client.get("/posts?topic=Tech", headers=nestor)
    assert r.status_code == 200
    posts = r.json()
    assert len (posts) == 3
    assert {p["id"] for p in posts }== set(post_ids.values())
    for p in posts:
        assert p["likes"] == 0
        assert p["dislikes"] == 0
        assert p["comments"] == []

    #TC08 Nick and Olga like Mary’s post
    mary_id, nick_id, olga_id = post_ids["mary"],post_ids["nick"], post_ids["olga"]
    def react(headers, post_id, value):
        return client.put(f"/posts/{post_id}/reaction", json={"value": value}, headers=headers)

    assert react(nick, mary_id, "like").status_code == 200
    assert react(olga, mary_id, "like").status_code == 200

    #TC09 Nestor likes Nick’s post and dislikes Mary’s post
    assert react(nestor, nick_id, "like").status_code == 200
    assert react(nestor, mary_id, "dislike").status_code == 200 

    #TC10 Counts show Mary with two likes and one dislike, and Nick with one like
    mary_post = client.get(f"/posts/{mary_id}", headers=nestor).json()
    nick_post = client.get(f"/posts/{nick_id}", headers=nestor).json()
    assert (mary_post ["likes"],mary_post["dislikes"]) == (2,1)
    assert nick_post["likes"] == 1
    
    #TC11 Mary’s attempt to like her own post is rejected
    assert react(mary, mary_id, "like").status_code == 403 

    #TC12 Nick and Olga each add at least two comments to Mary’s post
    for headers in (nick,olga):
        for i in (1,2):
            r = client.post(f"/posts/{mary_id}/comments", json={"body": f"comment {i}"}, headers=headers)
            assert r.status_code ==201, r.text
    
    #TC13 Browsing returns the correct reaction counts and comments
    mary_post = client.get(f"/posts/{mary_id}", headers=nestor).json()
    assert len(mary_post["comments"]) == 4 
    assert (mary_post["likes"], mary_post["dislikes"]) == (2,1)
    
    #TC14 Nestor creates a Health post
    r = client.post("/posts", json={ 
        "title": "Nestor Health post", "body": "Body from nestor",
        "expires_at":(clock.now +timedelta(hours=1)).isoformat() +"Z",
        "topics":["Health"],
    }, headers=nestor)
    assert r.status_code == 201, r.text
    health_id = r.json()["id"]

    #TC15 Health browsing returns the appropriate Health post
    r = client.get("/posts?topic=Health",headers=olga)
    assert r.status_code == 200
    assert [p["id"] for p in r.json()] == [health_id]

    #TC16 Mary comments on Nestor’s live Health post
    r = client.post(f"/posts/{health_id}/comments", json={"body": "Mary on Health"}, headers=mary)
    assert r.status_code == 201, r.text

    #Move clock past the health expiry; the Tech posts stay live
    clock.now = clock.now + timedelta(hours=2)
   
    #TC17 Mary’s attempted reaction after its expiry is rejected
    assert react (mary, health_id, "like").status_code == 409
    
    #TC18 The expired Health post remains readable with its existing comment
    r = client.get(f"/posts/{health_id}", headers=mary)
    assert r.status_code == 200
    assert r.json()["status"] == "Expired"
    assert len(r.json()["comments"]) == 1

    #TC19 Expired-post browsing for Sport returns an empty list when none exist
    r = client.get("/posts?topic=Sport&status=Expired", headers=mary)
    assert r.status_code == 200
    assert r.json() == []
    
    #TC20 Mary’s post is the most-active Tech post while the relevant Tech posts remain live
    r = client.get("/topics/Tech/most-active", headers=mary)
    assert r.status_code == 200
    assert [p["id"] for p in r.json()] == [mary_id]