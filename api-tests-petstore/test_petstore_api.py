import requests

BASE = "https://petstore.swagger.io/v2/pet"
TEST_PET_ID = 9991001


def test_create_pet_positive():
    body = {
        "id": TEST_PET_ID,
        "name": "doggo",
        "status": "available"
    }
    r = requests.post(BASE, json=body)
    assert r.status_code in (200, 201)
    assert r.json().get("name") == "doggo"


def test_get_pet_positive():
    r = requests.get(f"{BASE}/{TEST_PET_ID}")
    assert r.status_code == 200
    assert r.json().get("id") == TEST_PET_ID


def test_update_pet_positive():
    body = {
        "id": TEST_PET_ID,
        "name": "doggo-updated",
        "status": "sold"
    }
    r = requests.put(BASE, json=body)
    assert r.status_code == 200
    data = r.json()
    assert data.get("name") == "doggo-updated"
    assert data.get("status") == "sold"


def test_delete_pet_positive():
    r = requests.delete(f"{BASE}/{TEST_PET_ID}")
    assert r.status_code == 200


def test_get_pet_negative_not_found():
    r = requests.get(f"{BASE}/{TEST_PET_ID}")
    assert r.status_code == 404
