from services.kr_whoa_service import KRWhoaService
from services.video_concat_service import VideoConcatService
from typing import List 
from models.video_audio_part import VideoAudioPart

krWhoaService = KRWhoaService()

def getWhoasUnderDirectors():
    print("Calling getWhoasUnderDirectors tool")
    return krWhoaService.getWhoasUnderDirectos()
    
def getWhoasInMovies():
    print("Calling getWhoasInMovies tool")
    return krWhoaService.getWhoasInMovies()

def getWhoasInYears():
    print("Calling getWhoasInYears tool")
    return krWhoaService.getWhoasInYears()

def getWhoasByCharacters():
    print("Calling getWhoasByCharacters tool")
    return krWhoaService.getWhoasByCharacters()

def combineVideosWithAudio(parts : List[VideoAudioPart]):
    print("Calling combineVideosWithAudio tool")
    return VideoConcatService.combineVideos(parts)

