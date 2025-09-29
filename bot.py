import os
import asyncio
from aiogram import Bot, Dispatcher, types
from yt_dlp import YoutubeDL

TOKEN = os.getenv("BOT_TOKEN")  # токен возьмём из переменных окружения

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def download_video(message: types.Message):
    url = message.text.strip()

    if not url.startswith("http"):
        await message.answer("Пришли ссылку на YouTube или Instagram 🙂")
        return

    await message.answer("⏳ Скачиваю видео...")

    try:
        ydl_opts = {
            "outtmpl": "%(title)s.%(ext)s",
            "format": "mp4",
        }
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, "rb") as video:
            await message.answer_video(video)

    except Exception as e:
        await message.answer(f"Ошибка: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
