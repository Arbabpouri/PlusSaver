import aiohttp
from typing import Optional
from uuid import uuid4
from pydantic import BaseModel
from .shcemas import MediaDownloaded
from .base import BaseDownloader



class DownloadResponseMedia(BaseModel):
    formatId: int | str | None = None
    label: str | None = None
    type: str | None = None
    ext: str | None = None
    quality: str | None = None
    width: int | None = None
    height: int | None = None
    url: str | None = None
    bitrate: int | None = None
    fps: int | None = None
    audioQuality: str | None = None
    audioSampleRate: str | None = None
    mimeType: str | None = None
    duration: int | None = None
    
    
class DownloadResponseMedias(BaseModel):

    formats: list[DownloadResponseMedia] | None = None
    thumbnailUrl: str | None = None
    defaultFormatId: int | None = None
    duration: str | None = None
    title: str | None = None


class Youtube(BaseDownloader):
    
    def __init__(self, url: str) -> None:
        super().__init__(url)
        self.__api_url = "https://submagic-free-tools.fly.dev/api/youtube-info"
        self.__data = {
            "url": str(self.url)
        }
        
        self.__headers = {
            # "content-type": "application/json",
            # # "Content-Length": "<calculated when request is sent>",
            # # "Host": "<calculated when request is sent>",
            # "user-agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
            # "accept": "*/*",
            # "accept-language": "en-US,en;q=0.9",
            # "accept-encoding": "gzip, deflate, br",
            # "connection": "keep-alive",
            
            # "accept": "*/*",
            # "accept-encoding": "gzip, deflate, br, zstd",
            # "accept-language": "en-US,en;q=0.9",
            # # content-length: 53
            # "content-type": "application/json",
            # "origin": "https://submagic-free-tools.fly.dev",
            # "priority": "u=1, i",
            # "referer": "https://submagic-free-tools.fly.dev/youtube-downloader",
            # "sec-ch-ua": '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
            # "sec-ch-ua-mobile": "?1",
            # "sec-ch-ua-platform": '"Android"',
            # "sec-fetch-dest": "empty",
            # "sec-fetch-mode": "cors",
            # "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_5) AppleWebKit/600.7.12 (KHTML, like Gecko) Version/7.1.7 Safari/537.85.16",
        }
                
    async def download_media(self, is_video: Optional[bool] = True) -> MediaDownloaded:
        
        try:
                    
            async with aiohttp.ClientSession() as session:
                    
                async with session.post(url=self.__api_url, data=self.__data, headers=self.__headers) as response:
                
                    if response.status == 200:
                                                    
                        data = await response.json()
                        medias = DownloadResponseMedias(**data)
                        
                        title = medias.title

                        for media in medias.formats:
                            
                            if (is_video and media.type == 'video_with_audio') or (not is_video and media.type == 'audio' and media.ext == "m4a"):
                                
                                url = media.url
                                del medias

                                try:

                                    async with session.get(url) as media:

                                        if media.status == 200:

                                            file_path = fr"{self.save_video_path}/{uuid4()}.mp4" if is_video else fr"{self.save_music_path}/{uuid4()}.mp3"

                                            with open(file_path, "wb") as file:
                                                file.write(await media.read())
                                            
                                            del media
                                            
                                            return MediaDownloaded(MEDIA=file_path, TITLE=title, RESULT=True)
                                        
                                        else:
                                            return MediaDownloaded(MEDIA=url, TITLE=title, RESULT=True)
                                
                                except Exception as e:
                                    print("erro in download_media in youtube : ", e)
                                    return MediaDownloaded(MEDIA=url, TITLE=title, RESULT=True)
                                
                                break
                            
                        else:
                            return MediaDownloaded(RESULT=None)
                                        
        except Exception as e:
            print("Error is Youtube download media :", e)
        
        return MediaDownloaded(RESULT=False)
