from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv 
from services.constants import START_INDEX, END_INDEX 
load_dotenv()
class KRWhoaService:
    def __init__(self):
        self.whoClient = BaseHTTPClient(os.environ["KEANU_BASE_URL"])
        self.allWhoas = None 

    def _getAllWhoas(self):
        try:
            self.allWhoas = self.whoClient.getCall(f"whoas/ordered/{START_INDEX}-{END_INDEX}")
        except Exception as e:
            print("Error getting whoas", e)
            raise e 
    
    def _orderByKeyWhoas(self, key : str):
        result = {}
        try:
            if self.allWhoas is None or len(self.allWhoas) == 0:
                self._getAllWhoas()
            for d in self.allWhoas:
                if d[key] not in result:
                    result[d[key]] = []
                result[d[key]].append(d)
        except Exception as e:
            print("Error ordering whoas")
        return result 
        
    def getWhoasUnderDirectos(self):
        return self._orderByKeyWhoas("director")
    
    def getWhoasInMovies(self):
        return self._orderByKeyWhoas("movie")

    def getWhoasInYears(self):
        return self._orderByKeyWhoas("year")
    
    def getWhoasByCharacters(self):
        return self._orderByKeyWhoas("character")
    
