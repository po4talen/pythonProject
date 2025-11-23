BASE_URL = "https://reqres.in"

def test_get_user(api_client):
    response = api_client.get(f"{BASE_URL}/api/users/2")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["id"] == 2


def test_create_user(api_client):
    body = {"first_name": "Valik", "job": "QA Engineer"}
    response = api_client.post(f"{BASE_URL}/api/users", json=body)
    assert response.status_code == 201
    body = response.json()
    assert "createdAt" in body, "Response missing 'createdAt' timestamp"

def test_update_user(api_client):
    body = {"first_name": "Valintin", "job": "General QA Engineer"}
    response = api_client.put(f"{BASE_URL}/api/users/222", json=body)
    assert response.status_code == 200
    body = response.json()
    assert "updatedAt" in body, "Response missing 'updatedAt' timestamp"

def test_delete_user(api_client):
    response = api_client.delete(f"{BASE_URL}/api/users/222")
    assert response.status_code == 204
