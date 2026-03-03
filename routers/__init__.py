from aiogram import Router
from .start import start_router
from .searcher import search_router
from .skysound import skysound_router

root_router = Router()
root_router.include_routers(
    start_router,
    search_router,
    skysound_router
)