from . import Client
import requests

class _Stream():
    def __init__(self, client:Client):
        self.client = client
        self.api_url = client.api_url + "chat/"
        
    def get_current_stream(self):
        r = requests.get(self.api_url, stream=True)
    