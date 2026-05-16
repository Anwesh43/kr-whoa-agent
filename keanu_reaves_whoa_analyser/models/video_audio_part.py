from pydantic import BaseModel

class VideoAudioPart(BaseModel):
    videoURL: str 
    audioURL: str 