import telebot
import json
import os

# قراءة التوكن والآيدي من متغيرات Railway
TOKEN = os.getenv("TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

bot = telebot.TeleBot(TOKEN)

DATA_FILE = "database.json"

# التأكد من وجود قاعدة البيانات
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"users": {}, "payments": {}}, f, ensure_ascii=False, indent=4)

def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "⭐ أهلاً بك في البوت!\n\nأرسل /buy لشراء خدمة.")

@bot.message_handler(commands=['buy'])
def buy(msg):
    bot.reply_to(msg, "💳 لتحويل سرياتيل كاش:\n\n📌 **كود التحويل:** `38594342`\n\nبعد التحويل أرسل لقطة شاشة إلى المطور.")

@bot.message_handler(commands=['admin'])
def admin(msg):
    if msg.from_user.id != OWNER_ID:
        return bot.reply_to(msg, "❌ ليس لديك صلاحية.")
    bot.reply_to(msg, "✔ مرحباً مطور البوت!")

bot.infinity_polling()
