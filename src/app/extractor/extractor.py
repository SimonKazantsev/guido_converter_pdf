from app.s3.client.client import S3Client
import aiofiles


class FileExtractor:
    """Занимается зазгрузкой и отправкой файлов."""

    def __init__(self, s3_client: S3Client) -> None:
        self._s3_client = s3_client
    
    async def download_file(self, file_url: str) -> str:
        filename = file_url.split('/')[-1]
        await self._s3_client.get_object(key = filename)
        return filename

    async def upload_file(self, filename: str):
        async with aiofiles.open(filename, 'rb') as data:
            self._s3_client.upload_file()
