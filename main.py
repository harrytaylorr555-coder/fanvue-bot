import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask
from threading import Thread

# Логирование
logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("8573769333:AAFG8B0v8qie95voSZXv1lb_8Kn3yPo-QNg")

# Flask для пинга
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()


# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот работает ✅")


def main():
    keep_alive()

    app_bot = ApplicationBuilder().token(TOKEN).build()

    app_bot.add_handler(CommandHandler("start", start))

    app_bot.run_polling()


if __name__ == "__main__":
    main()
