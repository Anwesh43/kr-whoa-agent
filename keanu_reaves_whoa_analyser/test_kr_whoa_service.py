import time 
from services.kr_whoa_service import KRWhoaService

krwhoaService = KRWhoaService()

if __name__ == "__main__":
    print("Get whoas in a year")
    time.sleep(1)
    print(krwhoaService.getWhoasInYears())
    time.sleep(1)
    print(krwhoaService.getWhoasInMovies())
    time.sleep(1)
    print(krwhoaService.getWhoasByCharacters())
    time.sleep(1)
    print(krwhoaService.getWhoasUnderDirectos())