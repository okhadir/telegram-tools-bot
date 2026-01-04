import telebot
import json
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8233906108:AAEbwYCT2PEuE2BtFhMCegMAqUL6vzRZg-8"
bot = telebot.TeleBot(TOKEN)

# تحميل الأدوات من JSON
with open("tools.json", "r", encoding="utf-8") as f:
    tools = json.load(f)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 مرحبا بك\n\nاستعمل /tools لعرض الأدوات المتوفرة."
    )

@bot.message_handler(commands=['tools'])
def tools_menu(message):
    markup = InlineKeyboardMarkup()
    for tool in tools:
        markup.add(InlineKeyboardButton(tool, callback_data=tool))
    bot.send_message(message.chat.id, "🧰 اختر أداة:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data in tools)
def tool_info(call):
    tool = call.data
    info = tools[tool]

    text = (
        f"🔹 *{tool}*\n\n"
        f"📌 *شنو كتدير:*\n{info['description']}\n\n"
        f"⚙️ *طريقة التثبيت ف Termux:*\n"
        f"`{info['install']}`"
    )

    bot.send_message(call.message.chat.id, text, parse_mode="Markdown")

bot.infinity_polling()
