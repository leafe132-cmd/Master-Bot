import telebot
import requests
import random
import string
import threading
import time

# إعداداتك الخاصة
BOT_TOKEN = "7979323842:AAFB_LAZI1wN5462k-AgMaSkw5YgplJBARw"
MY_ID = 7755049597  # الآيدي الخاص بك
bot = telebot.TeleBot(BOT_TOKEN)

is_hunting = False

def generate_user():
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(5))

def hunting_loop(chat_id):
    global is_hunting
    while is_hunting:
        user = generate_user()
        try:
            url = f"https://www.tiktok.com/@{user}"
            # فحص سريع للمتاح
            if requests.get(url, timeout=3).status_code == 404:
                bot.send_message(chat_id, f"🎯 صيد متاح جديد:\n👤 @{user}")
        except:
            pass
        time.sleep(0.5)

@bot.message_handler(commands=['start'])
def start_menu(message):
    if message.chat.id == MY_ID:
        markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("🚀 بدء الصيد", "🛑 إيقاف الصيد")
        bot.send_message(MY_ID, "مرحباً بك في لوحة تحكم صياد تيك توك الخاص بك:", reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def handle_control(message):
    global is_hunting
    if message.chat.id == MY_ID:
        if message.text == "🚀 بدء الصيد":
            if not is_hunting:
                is_hunting = True
                threading.Thread(target=hunting_loop, args=(MY_ID,)).start()
                bot.send_message(MY_ID, "✅ تم تفعيل الصيد بنجاح!")
            else:
                bot.send_message(MY_ID, "⚠️ الصيد يعمل بالفعل!")
        elif message.text == "🛑 إيقاف الصيد":
            is_hunting = False
            bot.send_message(MY_ID, "🛑 تم إيقاف الصيد.")

bot.infinity_polling()
