import requests


def get_event_page(url):
    source = requests.get(url).text
    return source
