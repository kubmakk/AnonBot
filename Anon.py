import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart

TOKEN = "YOUR TOKEN"

ADMIN_ID = 

bot = Bot(token=TOKEN)
dp = Dispatcher()


reply_storage = {}


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    """"""
    await message.answer(
        "👋 Привет! Я бот для анонимных сообщений.\n\n"
        "Напиши мне что угодно (текст, фото, голосовое), "
        "и я передам это администратору анонимно."
    )

@dp.message(F.from_user.id == ADMIN_ID, F.reply_to_message)
async def admin_reply(message: types.Message):
    """
    """
    original_msg_id = message.reply_to_message.message_id
    user_id = reply_storage.get(original_msg_id)

    if user_id:
        try:
            await message.copy_to(chat_id=user_id)
            await message.answer("✅ Ответ отправлен пользователю.")
        except Exception as e:
            await message.answer(f"❌ Не удалось отправить (пользователь заблокировал бота?): {e}")
    else:
        await message.answer("❌ Не найдено, кому отвечать (сообщение слишком старое или бот перезагружался).")

@dp.message(F.chat.type == "private")
async def user_message(message: types.Message):
    """
    """
    if message.from_user.id == ADMIN_ID:
        return

    try:
        sent_msg = await message.copy_to(chat_id=ADMIN_ID)
        
        await bot.send_message(
            chat_id=ADMIN_ID, 
            text="⬆️ Новое анонимное сообщение!", 
            reply_to_message_id=sent_msg.message_id
        )

        reply_storage[sent_msg.message_id] = message.from_user.id
        
        await message.answer("✅ Сообщение отправлено анонимно!")
        
    except Exception as e:
        await message.answer("Произошла ошибка при отправке.")
        logging.error(e)

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())