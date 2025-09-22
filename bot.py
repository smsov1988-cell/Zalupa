import os
import asyncio
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Привет, {user.first_name}! 👋\nГотов к новым заданиям?",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("/mytasks")]],
            resize_keyboard=True
        )
    )

async def mytasks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Пока заданий нет. Жди от учителя.")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("mytasks", mytasks))
    print("Бот запущен...")
    await app.run_polling()

if __name__ == '__main__':
    try:
        loop = asyncio.get_event_loop()
        loop.create_task(main())
        loop.run_forever()
    except KeyboardInterrupt:
        print("Бот остановлен.")
