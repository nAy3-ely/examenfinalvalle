import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app


def test_home():
    client = app.test_client()
    r = client.get("/")
    assert r.status_code == 200
