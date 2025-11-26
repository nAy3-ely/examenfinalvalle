from app import app

def test_home_status_code():
    response = app.test_client().get("/")
    assert response.status_code == 200

def test_home_content():
    response = app.test_client().get("/")
    assert b"Toapanta" in response.data
