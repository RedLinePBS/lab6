def test_get_unexisted_user(client):
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user(client):
    response = client.post("/api/v1/users/", json={"name": "Ivan", "age": 25, "male": True})
    assert response.status_code == 201
    assert isinstance(response.json(), int)

def test_get_users(client):
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

def test_update_user(client):
    create_resp = client.post("/api/v1/users/", json={"name": "Petr", "age": 30, "male": True})
    user_id = create_resp.json()
    update_resp = client.put(f"/api/v1/users/{user_id}", json={"name": "Petr Updated", "age": 31, "male": False})
    assert update_resp.status_code == 204
    get_resp = client.get(f"/api/v1/users/{user_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["name"] == "Petr Updated"

def test_delete_user(client):
    create_resp = client.post("/api/v1/users/", json={"name": "ToDelete", "age": 20, "male": True})
    user_id = create_resp.json()
    delete_resp = client.delete("/api/v1/users", params={"user_id": user_id})
    assert delete_resp.status_code == 204
    get_resp = client.get(f"/api/v1/users/{user_id}")
    assert get_resp.status_code == 404
