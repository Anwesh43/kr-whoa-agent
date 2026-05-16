from services.kr_whoa_service import KRWhoaService
from services.video_concat_service import VideoConcatService
from typing import List 
from models.video_audio_part import VideoAudioPart

krWhoaService = KRWhoaService()

def getWhoasUnderDirectors():
    print("Calling getWhoasUnderDirectors tool")
    return krWhoaService.getWhoasUnderDirectos()
    
def getWhoasInMovies(self):
    print("Calling getWhoasInMovies tool")
    return self._orderByKeyWhoas("movie")

def getWhoasInYears(self):
    print("Calling getWhoasInYears tool")
    return self._orderByKeyWhoas("year")

def getWhoasByCharacters(self):
    print("Calling getWhoasByCharacters tool")
    return self._orderByKeyWhoas("character")

def combineVideosWithAudio(parts : List[VideoAudioPart]):
    print("Calling combineVideosWithAudio tool")
    return VideoConcatService.combineVideos(parts)

