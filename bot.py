import asyncio
from aiogram import Bot, Dispatcher, types
from groq import Groq

BOT_TOKEN = "8674051315:AAHkyuM5_NW1w9EzK02jLM7RIQK2CDy6vA8"
GROQ_API_KEY = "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"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

client = Groq(api_key=GROQ_API_KEY)

@dp.message()
async def chat(message: types.Message):
    user_text = message.text

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "Ты полезный помощник, отвечай просто и понятно."},
                {"role": "user", "content": user_text}
            ]
        )

        answer = response.choices[0].message.content
        await message.answer(answer)

    except Exception as e:
        await message.answer(f"Ошибка: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())