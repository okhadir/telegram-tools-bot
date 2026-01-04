import telebot
import json
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8233906108:AAEbwYCT2PEuE2BtFhMCegMAqUL6vzRZg-8"
bot = telebot.TeleBot(TOKEN)

with open("tools.json", "r", encoding="utf-8") as f:
    tools = json.load(f)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 مرحبا بك\nكتب /tools لعرض الأدوات"
    )

@bot.message_handler(commands=['tools'])
def show_tools(message):
    keyboard = InlineKeyboardMarkup()
    for key, tool in tools.items():
        keyboard.add(
            InlineKeyboardButton(
                tool["title"],
                callback_data=key
            )
        )

    bot.send_message(
        message.chat.id,
        "🧰 اختار أداة:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def tool_info(call):
    tool = tools.get(call.data)
    if tool:
        bot.send_message(
            call.message.chat.id,
            f"{tool['title']}\n\n"
            f"📌 {tool['desc']}\n\n"
            f"⬇️ التثبيت:\n{tool['install']}\n\n"
            f"▶️ مثال:\n{tool['example']}"
        )

bot.infinity_polling()
