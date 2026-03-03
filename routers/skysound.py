import aiohttp
import bs4
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

skysound_router = Router()


async def fetch_songs(query):
    query = query.replace(" ", "-")
    url = f"https://{query}.skysound7.com/"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    async with aiohttp.ClientSession(headers=headers) as session:
        try:
            async with session.get(url, timeout=10) as resp:
                if resp.status != 200: return []
                soup = bs4.BeautifulSoup(await resp.text(), "html.parser")
                elements = soup.select("div.playlist-btn a.playlist-down")
                return [{"title": el.get("title"), "href": el.get("href")} for el in elements]
        except:
            return []


async def get_direct_mp3(track_url):
    if not track_url.startswith('http'):
        track_url = f"https://skysound7.com{track_url}"
    
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(track_url) as resp:
                soup = bs4.BeautifulSoup(await resp.text(), "html.parser")
                el = soup.select_one("#SongView")
                return el.get("href") if el else None
        except:
            return None

@skysound_router.callback_query(F.data == "confirm_search")
async def execute_search(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    query = data.get('query')
    await callback.message.edit_text(f" Шукаю <b>{query}</b> за кодом SkySound...", parse_mode="HTML")
    
    songs = await fetch_songs(query)
    if not songs:
        await callback.message.answer(" Нічого не знайдено.")
        return

    for song in songs[:3]:
        mp3 = await get_direct_mp3(song['href'])
        link = mp3 if mp3 else f"https://skysound7.com{song['href']}"
        await callback.message.answer(f"🎵 <b>{song['title']}</b>\n<a href='{link}'>Скачати MP3</a>", parse_mode="HTML")
    
    await state.clear()