def test_create_list_purchase(test_client):
    # create admin
    resp = test_client.post("/api/auth/register", json={
        "email": "admin@example.com",
        "password": "adminpass",
        "is_admin": True
    })
    assert resp.status_code == 200
    login = test_client.post("/api/auth/login", data={"username":"admin@example.com", "password":"adminpass"})
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create sweet (admin)
    r = test_client.post("/api/sweets", json={
        "name":"Laddu","category":"Milk","price":25.0,"quantity":10
    }, headers=headers)
    assert r.status_code == 200
    sweet = r.json()
    sid = sweet["id"]

    # register normal user and login
    test_client.post("/api/auth/register", json={"email":"u2@example.com","password":"pass","is_admin":False})
    login2 = test_client.post("/api/auth/login", data={"username":"u2@example.com", "password":"pass"})
    token2 = login2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    # purchase 2
    buy = test_client.post(f"/api/sweets/{sid}/purchase", json={"amount":2}, headers=headers2)
    assert buy.status_code == 200
    assert buy.json()["quantity"] == 8

    # attempt to purchase more than available
    over = test_client.post(f"/api/sweets/{sid}/purchase", json={"amount":100}, headers=headers2)
    assert over.status_code == 400
