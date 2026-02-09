import telebot
import os

TOKEN = os.getenv("8573769333:AAFG8B0v8qie95voSZXv1lb_8Kn3yPo-QNg")

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет! Бот работает 24/7."
    )


@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(
        message.chat.id,
        "Команды:\n/start\n/help"
    )


@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "Принял ✅")


bot.infinity_polling()
