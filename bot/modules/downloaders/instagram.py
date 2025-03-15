from asyncio import sleep
from uuid import uuid4
from moviepy import VideoFileClip
import aiohttp
import json
import re
import os
from .shcemas import MediaDownloaded, MediasDownloaded
from .base import BaseDownloader


class Instagram(BaseDownloader):
    
    def __init__(self, url: str) -> None:
        super().__init__(url)
        self.__api_url = "https://submagic-free-tools.fly.dev/api/instagram-download"
        self.__data = {
            "url": str(self.url)
        }
        
        self.__headers = {
            "user-agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36"
        }

    async def download_media(self) -> MediaDownloaded:
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url=self.__api_url, data=self.__data, headers=self.__headers) as response:
                
                if response.status == 200:
                    response_data = await response.json()
                    download_url = response_data.get('downloadLink')
                    caption = response_data.get('videoTitle')
                    del response
                    del response_data
                    async with session.get(download_url) as media:
                        if media.status == 200:
                            
                            media_path = self.save_video_path + f"/{uuid4()}.mp4"
                            with open(media_path, 'wb') as file:
                                file.write(await media.read())
                            
                            return MediaDownloaded(MEDIA=media_path, CAPTION=caption, RESULT=True, TITLE='Instagram Video')
                    
                        return MediaDownloaded()
            
                return MediaDownloaded(RESULT=False)


class InstagramV2(BaseDownloader):
    def __init__(self, url: str) -> None:
        super().__init__(url)
        self.__api_url_get_job = "https://app.publer.io/hooks/media"
        self.__api_url_get_medias = "https://app.publer.io/api/v1/job_status"
        self.__data = {
            "url": self.url
        }
        
        self.__data = json.dumps(self.__data, indent=4)
        self.__headers = {
            "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
            "Referer": "https://publer.io/",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "Cache-Control": "no-cache",
            "Postman-Token": "7215ab1c-377c-4f9f-bda9-548a989483c4",
            "Host": "app.publer.io",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Content-Length": str(len(self.__data)),
        }
        
    async def download_media(self) -> MediaDownloaded:
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url=self.__api_url_get_job, data=self.__data, headers=self.__headers) as get_job_response:
                if get_job_response.status != 200:
                    return MediaDownloaded(RESULT=False)
                
                job_id = await get_job_response.json()
                job_id = job_id.get("job_id")
                
                while True:
                                
                    async with session.get(url=self.__api_url_get_medias + f"/{job_id}") as get_media_response:

                        if get_media_response.status != 200:
                            return MediaDownloaded(RESULT=None)
                        
                        medias = MediasDownloaded()
                        medias.MEDIAS = []
                        medias_info = await get_media_response.json()

                        if medias_info.get("status") == "working":
                            await sleep(2)
                            continue
                        
                        for media in medias_info.get("payload"):
                            async with session.get(media.get("path")) as m:
                                ext = "mp4" if media.get("type") == "video" else "jpg"
                                path = f"{self.save_video_path}/{uuid4()}.{ext}"
                                with open(path, "wb") as file:
                                    file.write(await m.read())
                            media_obj = MediaDownloaded(
                                MEDIA=path,
                                TITLE="Instagram Media",
                                CAPTION=media.get("caption"),
                                RESULT=True
                            )
                            medias.MEDIAS.append(media_obj)
                                                    
                        return medias
        
        return MediaDownloaded(RESULT=None)


class InstagramV3(BaseDownloader):

    def __init__(self, url):
        super().__init__(url)
        self.__url = url
        self.__api_url = "https://savevideo.to/api/ajaxSearch"
        self.__vid_pattern = r'<a href="(.*?)" class="abutton is-success is-fullwidth  btn-premium mt-3" rel="nofollow" title="Download Video"'
        self.__img_pattern = r'<a id="(.*?)" href="(.*?)" class="abutton is-success is-fullwidth  btn-premium mt-3" rel="nofollow" title="Download Image"'
    
        self.__data = {
            'k_exp': '1740768308',
            'k_token': '29497fed40bf88b313de1db80f9063f6c0f4dc435c2c596f28c31a5dbfe6a8da',
            'q': str(self.__url),
            't': 'media',
            'lang': 'en',
            'v': 'v2'
        }

        self.__headers = {

        }


    async def download_music(self) -> MediasDownloaded:
        
        medias: MediasDownloaded = await self.download_video(True)
        
        if isinstance(medias, MediaDownloaded):
            medias = MediasDownloaded(MEDIAS=[medias])

        if not medias.MEDIAS:
            return medias
                        
        for media in medias.MEDIAS[:]:

            try:

                if not media.RESULT:
                    continue
            
                if media.MEDIA.endswith('mp4'):

                    with VideoFileClip(media.MEDIA) as video:
                        with video.audio as audio:

                            music = f"{self.save_music_path}/{uuid4()}.mp3"

                            if not audio:
                                if os.path.exists(media.MEDIA):
                                    os.remove(media.MEDIA)
                                continue

                            audio.write_audiofile(music, logger=None)

                    if os.path.exists(media.MEDIA):
                        os.remove(media.MEDIA)

                    media.MEDIA = music
                    
                else:

                    if os.path.exists(media.MEDIA):
                        os.remove(media.MEDIA)

                    medias.MEDIAS.remove(media)
            
            except Exception as e: 

                if os.path.exists(media.MEDIA):
                    os.remove(media.MEDIA)

                medias.MEDIAS.remove(media)

                print("error in download instagram music : ", e)

        return medias


    async def download_video(self, download_music: bool = False) -> MediasDownloaded:

        async with aiohttp.ClientSession() as session:

            async with session.post(url=self.__api_url, data=self.__data, headers=self.__headers) as response:

                if response.status != 200:
                    return MediaDownloaded(RESULT=False)                

                if result := await response.json():

                    result = result.get('data')
                                                        
                    urls = re.findall(self.__vid_pattern, result)

                    if not download_music:
                        urls += list(map(lambda x: x[1], re.findall(self.__img_pattern, result)))

                    if not urls:
                        return MediaDownloaded(RESULT=None)
                                        
                    medias = MediasDownloaded()
                    medias.MEDIAS = []

                    try:
                    
                        for media in urls:

                            async with session.get(str(media)) as m:

                                ext = m.headers.get('content-type').split("/")[-1]
                                if ext == "webp": 
                                    ext = "jpg"
                                path = f"{self.save_video_path}/{uuid4()}.{ext}"

                                with open(path, "wb") as file:
                                    file.write(await m.read())

                                media_obj = MediaDownloaded(
                                    MEDIA=path,
                                    RESULT=True
                                )

                                medias.MEDIAS.append(media_obj)
                        
                    except: pass
                    
                    if medias.MEDIAS:                            
                        return medias
        
        return MediaDownloaded(RESULT=None)


class InstagramV4(BaseDownloader):

    def __init__(self, url):
        super().__init__(url)

        self.__url = url
        self.__api_url = f"https://api.instantdp.com/igdl"
        self.__data = {
            "url": str(self.__url)
        }
        self.__data = json.dumps(self.__data)
        self.__header = {
            "postman-token": "c93e617f-c2bd-47ad-b27b-a9770e4829d9",
            "Host": "api.instantdp.com",
            "Content-Type": "application/json",
            "Content-Length": str(len(self.__data)),
            "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
        }
        self.__header_media = {
            "Host": "api.instantdp.com",
            "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
        }

    async def download_video(self) -> MediaDownloaded | MediasDownloaded:

        async with aiohttp.ClientSession() as session:

            async with session.post(url=self.__api_url, headers=self.__header, data=self.__data) as response:
    
                if response.status != 200:
                    return MediaDownloaded(RESULT=False)
                
                if result := await response.json():
                    status = result.get('success', None)

                    if not status:
                        return MediaDownloaded(RESULT=None)
            
                medias = result.get("data", None)

                if not medias:
                    return MediaDownloaded()
                                
                all_medias = MediasDownloaded(MEDIAS=[])
                first_media_url = None

                for media in medias[:100]:

                    try:

                        url = media.get('url', None)

                        if url and str(url) == first_media_url:  # if media exist
                            break
                        
                        async with aiohttp.ClientSession() as get_media:


                            if url:

                                async with get_media.get(url=str(url)) as media_geted:

                                    if media_geted.status != 200:
                                        continue

                                    ext = media_geted.headers.get("Content-Type", None)

                                    if not ext:

                                        return MediaDownloaded()

                                    if ext in ("application/octet-stream", "video/mp4"):
                                        ext = ".mp4"
                                    elif ext == "image/jpeg": 
                                        ext = ".jpg"
                                    else:
                                        continue

                                    path = f"{self.save_video_path}/{uuid4()}{ext}"

                                    with open(path, "wb") as file:
                                        file.write(await media_geted.read())

                                    all_medias.MEDIAS.append(
                                        MediaDownloaded(RESULT=True, MEDIA=path)
                                    )

                                    if not first_media_url:
                                        first_media_url = str(url)


                    except Exception as e:
                        print(e)

                if all_medias.MEDIAS:
                    return all_medias
        
        return MediaDownloaded(RESULT=None)
    