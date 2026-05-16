import requests 

class BaseHTTPClient:
    def __init__(self, baseURL):
        self.baseURL = baseURL
    
    def getCall(self, endpoint : str):
        response = requests.get(f"{self.baseURL}/{endpoint}")
        response.raise_for_status()
        return response.json()

    @staticmethod
    def downloadMediaURL(url : str):
        response = requests.get(url)
        response.raise_for_status()
        return response.content 
