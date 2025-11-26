from app import app

def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    data = res.get_json()
    assert data["apellido"] == "toapanta"
    assert data["version"] == "1.0.5"

def test_ai():
    client = app.test_client()
    res = client.post("/ai", json={"prompt": "hola"})
    assert res.status_code == 200
    data = res.get_json()
    assert "reply" in data
