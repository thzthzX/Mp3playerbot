
from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery 
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

search_router = Router()

class SearchState(StatesGroup):
    waiting_for_query = State()



@search_router.message()
async def confirm_query(message: Message, state: FSMContext):
    await state.update_data(query=message.text)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=" Шукати зараз", callback_data="confirm_search")]
    ])
    await message.answer(f"Шукаємо: <b>{message.text}</b>?", reply_markup=kb, parse_mode="HTML")