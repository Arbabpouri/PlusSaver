import aiohttp
from .shcemas import MediaDownloaded
from .base import BaseDownloader


class Spotify(BaseDownloader):
    
    def __init__(self, url: str) -> None:
        super().__init__(url)

        self.__find_url = f"https://api.fabdl.com/spotify/get?url={self.url}"
        self.__artist_name = "spotify_music"  # set mishavad dar __find
        self.__finded_url = None  # set mishavad dar __find
        self.__header = {
            "Host": "api.fabdl.com",
            "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
            "Origin": "https://keepvid.ch",
            "Referer": "https://keepvid.ch/spotify-download-new12?_client=en-US.win.pc&_version=common_20250123124521",
            "Content-Type": "application/json",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-US,en;q=0.9,fa;q=0.8",
            # "Postman-Token": "7215ab1c-377c-4f9f-bda9-548a989483c4",
            # "Accept-Encoding": "gzip, deflate, br",
            # "Content-Length": str(len(self.__data)),
        }
    

    async def __find(self) -> str:

        async with aiohttp.ClientSession() as session:

            async with session.get(self.__find_url, headers=self.__header) as find_track:

                if find_track.status != 200:
                    return MediaDownloaded()
                
                result = await find_track.json()
                result = result.get("result")

                track_id = result.get("id")
                gid = result.get("gid")

                self.__artist_name = f"{result.get('artists')}-{result.get('name')}"
                self.__finded_url = f"https://api.fabdl.com/spotify/mp3-convert-task/{gid}/{track_id}" if (track_id and gid) else None
                
                return self.__finded_url


    async def download_track(self) -> MediaDownloaded:

        await self.__find()  # for find and set music name and finded url
        
        if not self.__finded_url:
            print(1)
            return MediaDownloaded()
        
        async with aiohttp.ClientSession() as session:

            async with session.get(self.__finded_url, headers=self.__header) as dl_url:

                if dl_url.status != 200:
                    return MediaDownloaded()
                
                result = await dl_url.json()
                result = result.get("result")
                
                if result.get('status') != 3:
                    return MediaDownloaded(RESULT=False)
                

                download_link = result.get("download_url")
                download_link = f"https://api.fabdl.com{download_link}" if download_link else None

            async with session.get(download_link, headers=self.__header) as downloaded:
                
                if downloaded.status != 200:
                    return MediaDownloaded(RESULT=False)
                
                ext = "mp3"
                path = f"{self.save_music_path}/{self.__artist_name}.{ext}"

                with open(path, "wb") as music:
                    music.write(await downloaded.read())
                
                return MediaDownloaded(MEDIA=path, TITLE=self.__artist_name, CAPTION="Spotify Media 🎶", RESULT=True)

        return MediaDownloaded(RESULT=False)
