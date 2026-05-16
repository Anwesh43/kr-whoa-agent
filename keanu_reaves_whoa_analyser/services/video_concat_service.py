from moviepy import VideoFileClip, concatenate_videoclips, AudioFileClip
from services.base_http_client import BaseHTTPClient
from typing import List 
from datetime import datetime
from models.video_audio_part import VideoAudioPart

class VideoConcatService:
    @staticmethod
    def combineVideos(videoParts : List[VideoAudioPart]):
        videoClips = []
        for videoPart in videoParts:
            try:
                videoData = BaseHTTPClient.downloadMediaURL(videoPart.videoURL)
                videoURLParts = videoPart.videoURL.split("/")
                audioURLParts = videoPart.audioURL.split("/")
                lastVideoURLPart = videoURLParts[-1]
                lastAudioURLPart = audioURLParts[-1]
                print(f"Saving video in {lastVideoURLPart}")
                with open(lastVideoURLPart, "wb") as f:
                    f.write(videoData)
                audioData = BaseHTTPClient.downloadMediaURL(videoPart.audioURL)
                with open(lastAudioURLPart, "wb") as f:
                    f.write(audioData)
                vfc = VideoFileClip(lastVideoURLPart)
                afc = AudioFileClip(lastAudioURLPart)
                vfc.with_audio(afc)
                videoClips.append(vfc)
            except Exception as e:
                print("Error fetching and saving video", e)
        finalVideoClip = concatenate_videoclips(videoClips)
        fileName = f"result_{datetime.now()}.mp4"
        finalVideoClip.write_videofile(fileName, fps=24, codec = 'libx264', audio_codec = 'aac')
        return {
            "status": "success",
            "fileNameToSeeInLocal": fileName, 
        }
    