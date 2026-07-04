from aiogram import  F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

import app.keydoards as kb
from app.middlewares import TestMiddleware

router = Router()

router.message.outer_middleware(TestMiddleware())


class Reg(StatesGroup):
    name = State()
    number = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.reply(F"Hello.\nYour Id: {message.from_user.id}\nName: {message.from_user.first_name}",
                        reply_markup = kb.main)


@router.message(Command("help"))
async def gert_help(message: Message):
    await message.answer("Это команда /help")


@router.message(F.text == "Как дела?")
async def how_are_you(message: Message):
    await message.answer("OK!!")


@router.callback_query(F.data == "catalog")
async def catalog(callback: CallbackQuery):
    await callback.answer("Вы выбрали каталог", show_alert=True)
    await callback.message.edit_text("Hi!!!", reply_markup= await kb.inline_cars())


@router.message(Command("reg"))
async def reg_one(message: Message, state: FSMContext):
    await state.set_state(Reg.name)
    await message.answer("Введите ваше имя")


@router.message(Reg.name)
async def reg_two(message: Message, state: FSMContext):
    await state.update_data(name = message.text)
    await state.set_state(Reg.number)
    await message.answer("Введите ваш номер")


@router.message(Reg.number)
async def two_three(message: Message, state: FSMContext):
    await state.update_data(number=message.text)
    data = await state.get_data()
    await message.answer(f"Спасибо, регистрация завершена. \nИмя: {data['name']}\nНомер: {data['number']}")
    await state.clear()