import requests

BASE_URL = "https://practice-api-qa.herokuapp.com/api/products"

response_get = requests.get(f"{BASE_URL}/19566", headers={"accept": "*/*"})

print(f"Статус-код: {response_get.status_code}")
print(f"Ответ сервера: {response_get.json()}")

assert response_get.status_code == 200, f"Ожидали 200, получили {response_get.status_code}"
assert isinstance(response_get.json()['data']['price'], float)
assert isinstance(response_get.json()['data']['quantity'], int)

new_product = {
    "name": "Ноутбук",
    "description": "Мощный игровой ноутбук",
    "price": 1500.50,
    "quantity": 5
}
response_post = requests.post(BASE_URL, json=new_product, headers={"accept": "*/*"})

print(f"Статус-код: {response_post.status_code}")
print(f"Ответ сервера: {response_post.json()}")

updated_product = {
    "name": "Ноутбук",
    "description": "Обновленное описание",
    "price": 999.99,
    "quantity": 3
}

response_put = requests.put(f"{BASE_URL}/19566", json=updated_product, headers={"accept": "*/*"})

print(f"Статус-код: {response_put.status_code}")
print(f"Ответ сервера: {response_put.json()}")

response_delete = requests.delete(f"{BASE_URL}/19566", headers={"accept": "*/*"})

print(f"Статус-код: {response_delete.status_code}")
