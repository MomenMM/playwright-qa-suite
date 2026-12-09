import requests

base_url = "https://reqres.in/api"

def test_get_single_user():
    response = requests.get(base_url + "/users/2")

    assert response.status_code == 200


    user = response.json()["data"]
    assert user["id"] == 2
    assert user["email"] == "janet.weaver@reqres.in"
    
