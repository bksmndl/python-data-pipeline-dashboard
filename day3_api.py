import requests

url = "https://dummyjson.com/products"
response = requests.get(url)

data = response.json()
products = data["products"]

print("---- First 5 Products ----")
for i in range(5):
    print(f"{i+1}. {products[i]['title']} - ${products[i]['price']}")

print("\nTotal products:", len(products))
