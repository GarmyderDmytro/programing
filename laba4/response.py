import requests


def request_example():
    response = requests.get("https://api.github.com")
    return response