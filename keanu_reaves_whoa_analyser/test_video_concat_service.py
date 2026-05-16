from services.video_concat_service import VideoConcatService
from services.kr_whoa_service import KRWhoaService
from models.video_audio_part import VideoAudioPart

krwhoService = KRWhoaService()

if __name__ == "__main__":
    data = krwhoService.getWhoasUnderDirectos()
    directorWhoas = data["Thom Eberhardt"]
    urls = []
    for d in directorWhoas:
        video = d["video"]["480p"]
        urls.append(VideoAudioPart(videoURL = video, audioURL = d["audio"]))
    
    VideoConcatService.combineVideos(urls)
    