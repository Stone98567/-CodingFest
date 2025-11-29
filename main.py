import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command

# Включаем логирование, чтобы не пропустить важные сообщения
logging.basicConfig(level=logging.INFO)
# Объект бота
bot = Bot(token="8529799266:AAEUhF1hRsCSk1gU3x6klwewC03BZTEya24")
# Диспетчер
dp = Dispatcher()

# Хэндлер на команду /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет я сосиска, чтобы открыть маркет напиши(/market)!")


# Хэндлер на команду /market
@dp.message(Command("market"))
async def cmd_test1(message: types.Message):
    await message.reply("привет это магазин напиши /odezda /tehnika")

    @dp.message(Command("tehnika"))
    async def cmd_answer(message: types.Message):
        await message.answer("мониторы,ноутбуки,ПК")

# Хэндлер на команду /odezda
@dp.message(Command("odezda"))
async def cmd_test2(message: types.Message):
    await message.reply("напишите /katalog")

@dp.message(Command("katalog"))
async def cmd_answer(message: types.Message):
    await message.answer("/1.обувь,/2.футболки,/3.куртки")

@dp.message(Command("1"))
async def cmd_reply(message: types.Message):
    await message.reply('кросовки NIKE, спортивные кросовки для спортивного спорта, футбольные кросовки"')

@dp.message(Command("2"))
async def cmd_reply(message: types.Message):
    await message.reply('футболки для спортивного спорта,теплые,детские"')

@dp.message(Command("3"))
async def cmd_reply(message: types.Message):
    await message.reply('теплые куртки,меховые куртки,польто"')

# Запуск процесса поллинга новых апдейтов
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

