def test_register_and_login(test_client):
    # register user
    resp = test_client.post("/api/auth/register", json={
        "email": "user@example.com",
        "password": "secret",
        "is_admin": False
    })
    assert resp.status_code == 200
    # login
    login = test_client.post("/api/auth/login", data={"username":"user@example.com", "password":"secret"})
    assert login.status_code == 200
    token = login.json().get("access_token")
    assert token
