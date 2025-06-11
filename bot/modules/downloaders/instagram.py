import shortuuid
import aiohttp
from urllib.parse import urlparse
from .shcemas import MediaDownloaded, MediasDownloaded
from .base import BaseDownloader


class InstaSnapins(BaseDownloader):
    
    def __init__(self, url):
        super().__init__(url)
        
        
        self.__API_URL = "https://snapins.ai/action.php"
        self.__DATA = f"url={self.url}"
        self.__DATA = {
            "url": self.url,
        }
        self.__HEADERS = {
            "Content-Length": str(len(str(self.__DATA))),
            "Host": "snapins.ai",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Content-Type": "application/x-www-form-urlencoded",
        }
        
        self.__DOWNLOAD_HEADERS = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
        }
    
    async def download_media(self) -> MediasDownloaded:
        
        try:
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(20)) as session:
                
                async with session.post(url=self.__API_URL, data=self.__DATA, headers=self.__HEADERS) as get_medias:
                    
                    if get_medias.status != 200:
                        return MediasDownloaded()
                    results = await get_medias.json()
                    status = results.get('status', None)
                                        
                    if not (status and status == "success"):
                        return MediasDownloaded()
                                        
                    medias = results.get('data', None)
                    
                    if not medias:
                        return MediasDownloaded()
                                    
                medias_downloaded = MediasDownloaded(MEDIAS=[])  
                for media in medias:
                    
                    media_url = media.get('downloadUrl', None)
                    media_type = media.get("type", None)
                    parsed = urlparse(media_url)
                    if not media_url or not media_type or not parsed.netloc:
                        continue
                    
                    host = parsed.netloc
                    self.__DOWNLOAD_HEADERS["Host"] = host
                    
                    async with session.get(url=media_url, headers=self.__DOWNLOAD_HEADERS) as download_media:

                        if download_media.status != 200:
                            continue
                        
                        mime_type = "mp4" if media_type == "video" else "jpg"
                        media_path = f"{self.save_video_path}/{shortuuid.uuid()}.{mime_type}"
                        with open(media_path, "wb") as file:
                            file.write(await download_media.read())
                        
                        medias_downloaded.MEDIAS.append(
                            MediaDownloaded(
                                MEDIA=media_path,
                                RESULT=True
                            )
                        )
                    
                return medias_downloaded
        
        except Exception as e:
            
            print("error in insta downlaoder : ", e)
            return MediasDownloaded()


async def instagram_downloader(url: str):

    def check_result(media) -> bool:

        if (
            (isinstance(media, MediasDownloaded) and media.MEDIAS) or
            (isinstance(media, MediaDownloaded) and media.RESULT)
        ):

            return True
        return False
    
    media = await InstaSnapins(url=url).download_media()

    if check_result(media=media):
        return media

    return MediaDownloaded()
