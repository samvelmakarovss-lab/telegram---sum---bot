import telebot
import re
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

total = 0

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    global total
    if message.text:
        match = re.search(r'(\d+)\s*грн', message.text.lower())
        if match:
            total += int(match.group(1))
        if message.text == "/total":
            bot.reply_to(message, f"Общая сумма: {total} грн")
        if message.text == "/reset":
            total = 0
            bot.reply_to(message, "Сумма обнулена")

bot.infinity_polling()
