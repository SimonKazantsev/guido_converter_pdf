from aiofiles.os import remove


async def remove_file(file_path: str):
    """Удаление файла."""
    await remove(file_path)