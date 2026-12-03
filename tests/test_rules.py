#Adapted from class-4/solutions/auth-api/tests/test_auth.py
# https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/solutions/auth-api/tests/test_auth.py
#Used from lab code, hash/verify unit test from aut test but moved to a unit test file.
import pytest
from app.security import hash_password, verify_password
pytestmark = pytest.mark.unit

USER = {"email": "student@example.com", "password": "secret123"}

def test_hash_password():
    hashed = hash_password(USER["password"])
    assert hashed != USER["password"]
    assert verify_password(USER["password"], hashed)
    assert not verify_password("wrong", hashed)