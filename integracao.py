import requests

def enviar_pedido(pedido):
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.post(url, json=pedido)

    return response.status_code
