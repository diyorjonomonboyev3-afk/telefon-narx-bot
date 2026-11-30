import os
import threading
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is alive!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 8641518669  # O'zingizning Telegram ID raqamingiz (@userinfobot dan oling)

# Hamma narxlarni birdaniga boshqarish koeffitsiyenti:
# 1.0 = hozirgi narxlar | 0.8 = yana 20% arzonroq | 1.2 = 20% qimmatroq
NARX_FOIZI = 1.0

bot = telebot.TeleBot(TOKEN)
user_data = {}

# Arzonlashtirilgan bazaviy narxlar (so'mda)
CATALOG = {
    "Samsung": {
        "Galaxy A (Eski modellar)": {
            "Galaxy A10": 230000,
            "Galaxy A10s": 250000,
            "Galaxy A11": 280000,
            "Galaxy A12": 300000,
            "Galaxy A13": 480000,
            "Galaxy A20": 340000,
            "Galaxy A20s": 380000,
            "Galaxy A21s": 350000,
            "Galaxy A22": 460000,
            "Galaxy A30 / A30s": 390000,
            "Galaxy A31 / A32": 550000,
            "Galaxy A40 / A50": 550000,
            "Galaxy A51": 450000,
            "Galaxy A52 / A52s": 700000,
            "Galaxy A70 / A71": 780000,
        },
        "Galaxy A (Yangi modellar)": {
            "Galaxy A03 / A04": 380000,
            "Galaxy A05 / A05s / A06": 520000,
            "Galaxy A14 / A15 / A16": 720000,
            "Galaxy A23 / A24 / A25": 920000,
            "Galaxy A33 / A34 / A35": 1250000,
            "Galaxy A53 / A54 / A55": 1600000,
            "Galaxy A72 / A73": 1350000,
        },
        "Galaxy J / Grand / Eski": {
            "Galaxy J1 / J2 / J2 Prime": 140000,
            "Galaxy J3 / J4 / J4+": 200000,
            "Galaxy J5 / J5 Prime": 230000,
            "Galaxy J6 / J6+": 270000,
            "Galaxy J7 / J7 Prime / J8": 320000,
            "Galaxy Grand Prime / Core": 120000,
            "Galaxy A3 / A5 / A7 (2015–2017)": 280000,
            "Galaxy A6 / A7 / A8 (2018)": 380000,
        },
        "Galaxy S seriyasi": {
            "Galaxy S3 / S4 / S5": 180000,
            "Galaxy S6 / S6 Edge": 260000,
            "Galaxy S7 / S7 Edge": 360000,
            "Galaxy S8 / S8+": 500000,
            "Galaxy S9 / S9+": 620000,
            "Galaxy S10e / S10 / S10+": 880000,
            "Galaxy S20 / S20+ / S20 FE": 1200000,
            "Galaxy S20 Ultra": 1500000,
            "Galaxy S21 / S21+ / S21 FE": 1550000,
            "Galaxy S21 Ultra": 2050000,
            "Galaxy S22 / S22+": 1950000,
            "Galaxy S22 Ultra": 2800000,
            "Galaxy S23 / S23+": 2900000,
            "Galaxy S23 Ultra": 4200000,
            "Galaxy S24 / S24+": 3900000,
            "Galaxy S24 Ultra": 5600000,
            "Galaxy S25 / S25 Ultra": 6800000,
        },
        "Galaxy Note & Z seriyasi": {
            "Galaxy Note 2 / Note 3 / Note 4": 260000,
            "Galaxy Note 5": 350000,
            "Galaxy Note 8": 550000,
            "Galaxy Note 9": 750000,
            "Galaxy Note 10 / Note 10+": 1050000,
            "Galaxy Note 20 / Note 20 Ultra": 1650000,
            "Galaxy Z Flip 3 / Flip 4": 1350000,
            "Galaxy Z Flip 5 / Flip 6": 2600000,
            "Galaxy Z Fold 3 / Fold 4": 2800000,
            "Galaxy Z Fold 5 / Fold 6": 4800000,
        },
        "Galaxy M seriyasi": {
            "Galaxy M10 / M11 / M12": 400000,
            "Galaxy M13 / M14": 580000,
            "Galaxy M20 / M21 / M22": 520000,
            "Galaxy M30s / M31 / M32": 650000,
            "Galaxy M51 / M52 / M53": 950000,
        },
    },
    "iPhone": {
        "Barcha modellar": {
            "iPhone 5s / SE (1-avlod)": 200000,
            "iPhone 6 / 6 Plus": 280000,
            "iPhone 6s / 6s Plus": 360000,
            "iPhone 7": 480000,
            "iPhone 7 Plus": 650000,
            "iPhone 8": 720000,
            "iPhone 8 Plus": 920000,
            "iPhone X": 1100000,
            "iPhone XR": 1250000,
            "iPhone XS / XS Max": 1450000,
            "iPhone 11": 1800000,
            "iPhone 11 Pro / Pro Max": 2300000,
            "iPhone 12 / 12 mini": 2350000,
            "iPhone 12 Pro / Pro Max": 3100000,
            "iPhone 13 / 13 mini": 3200000,
            "iPhone 13 Pro / Pro Max": 4200000,
            "iPhone 14 / 14 Plus": 3900000,
            "iPhone 14 Pro / Pro Max": 5300000,
            "iPhone 15 / 15 Plus": 4900000,
            "iPhone 15 Pro / Pro Max": 6700000,
            "iPhone 16 / 16 Pro Max": 8000000,
            "iPhone 17 / 17 Pro": 1200000,
            "iPhone 17 / 17 Pro Max": 1500000,
            "iPhone 18 / 18 Pro Max": 1800000,
        }
    },
    "Redmi / Poco": {
        "Barcha modellar": {
            "Redmi 4A / 5A / 6A / 7A": 200000,
            "Redmi 8A / 9A / 9C / 10A": 300000,
            "Redmi 12C / 13C / 14C": 450000,
            "Redmi Note 4 / Note 5 / Note 6": 280000,
            "Redmi Note 7": 360000,
            "Redmi Note 8 / Note 8 Pro": 450000,
            "Redmi Note 9 / Note 9 Pro": 520000,
            "Redmi Note 10 / Note 10S": 650000,
            "Redmi Note 11 / Note 11S": 750000,
            "Redmi Note 12 / Note 12 Pro": 900000,
            "Redmi Note 13 / Note 13 Pro": 1150000,
            "Redmi Note 14 / Note 14 Pro": 1450000,
            "Poco X3 / X3 Pro": 780000,
            "Poco X4 / X5 / X6 Pro": 1350000,
        }
    }
}


def format_sum(amount):
    return f"{int(amount):,}".replace(",", " ") + " so'm"


@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add("Samsung", "iPhone", "Redmi / Poco")

    bot.send_message(
        chat_id,
        "📱 **Telefon narxlash botiga xush kelibsiz!**\n\nBrendni tanlang:",
        parse_mode="Markdown",
        reply_markup=markup
    )
    bot.register_next_step_handler(message, choose_series_or_model)


def choose_series_or_model(message):
    chat_id = message.chat.id
    brand = message.text

    if brand not in CATALOG:
        bot.send_message(chat_id, "Iltimos, pastdagi tugmalardan birini tanlang.")
        return start(message)

    user_data[chat_id]['brand'] = brand
    series_list = list(CATALOG[brand].keys())

    if len(series_list) == 1:
        only_series = series_list[0]
        user_data[chat_id]['series'] = only_series
        return show_models(chat_id, brand, only_series, message)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2, one_time_keyboard=True)
    buttons = [types.KeyboardButton(s) for s in series_list]
    markup.add(*buttons)

    bot.send_message(chat_id, "Samsung seriyasini tanlang:", reply_markup=markup)
    bot.register_next_step_handler(message, on_series_chosen)


def on_series_chosen(message):
    chat_id = message.chat.id
    brand = user_data[chat_id].get('brand')
    series = message.text

    if not brand or series not in CATALOG.get(brand, {}):
        bot.send_message(chat_id, "Iltimos, ro'yxatdagi seriyani tanlang.")
        return start(message)

    user_data[chat_id]['series'] = series
    show_models(chat_id, brand, series, message)


def show_models(chat_id, brand, series, message):
    models = list(CATALOG[brand][series].keys())
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2, one_time_keyboard=True)
    buttons = [types.KeyboardButton(m) for m in models]
    markup.add(*buttons)

    bot.send_message(chat_id, f"**{series}** modelini tanlang:", parse_mode="Markdown", reply_markup=markup)
    bot.register_next_step_handler(message, choose_memory)


def choose_memory(message):
    chat_id = message.chat.id
    model = message.text
    brand = user_data[chat_id].get('brand')
    series = user_data[chat_id].get('series')

    if not brand or not series or model not in CATALOG[brand][series]:
        bot.send_message(chat_id, "Iltimos, ro'yxatdagi modelni tanlang.")
        return start(message)

    user_data[chat_id]['model'] = model
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add("16 / 32 GB", "64 GB", "128 GB", "256 GB", "512 GB / 1 TB")

    bot.send_message(chat_id, "Xotira hajmini tanlang:", reply_markup=markup)
    bot.register_next_step_handler(message, choose_condition)


def choose_condition(message):
    chat_id = message.chat.id
    user_data[chat_id]['memory'] = message.text

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1, one_time_keyboard=True)
    markup.add(
        "Ideal (qirilmagan, ochilmagan)",
        "Yaxshi (kichik izlari bor)",
        "O'rtacha / Ta'mirlangan"
    )

    bot.send_message(chat_id, "Telefon holati qanday?", reply_markup=markup)
    bot.register_next_step_handler(message, choose_box)


def choose_box(message):
    chat_id = message.chat.id
    user_data[chat_id]['condition'] = message.text

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add("Bor (to'liq komplekt)", "Yo'q (faqat telefon)")

    bot.send_message(chat_id, "Karobka va hujjatlari bormi?", reply_markup=markup)
    bot.register_next_step_handler(message, calculate_price)


def calculate_price(message):
    chat_id = message.chat.id
    box = message.text
    user_data[chat_id]['box'] = box

    data = user_data[chat_id]
    price = CATALOG[data['brand']][data['series']][data['model']] * NARX_FOIZI

    # Xotira bo'yicha qo'shish/ayirish (arzonlashtirilgan)
    if data['memory'] == "16 / 32 GB":
        price -= 30000
    elif data['memory'] == "128 GB":
        price += 50000
    elif data['memory'] == "256 GB":
        price += 120000
    elif data['memory'] == "512 GB / 1 TB":
        price += 250000

    # Holati bo'yicha chegirma
    if "Yaxshi" in data['condition']:
        price -= int(price * 0.15)  # 15% arzonroq
    elif "Ta'mirlangan" in data['condition']:
        price -= int(price * 0.35)  # 35% arzonroq

    # Karobka-dokument yo'q bo'lsa
    if "Yo'q" in box:
        price -= 60000

    # Eng kam chegara
    if price < 80000:
        price = 80000

    # 10 000 so'mga yaxlitlash
    price = round(price / 10000) * 10000
    min_price = max(70000, price - 40000)
    max_price = price + 40000

    result_text = (
        f"✅ **Baholash natijasi:**\n\n"
        f"📱 **Model:** {data['model']}\n"
        f"💾 **Xotira:** {data['memory']}\n"
        f"🛠 **Holati:** {data['condition']}\n"
        f"📦 **Hujjat:** {data['box']}\n\n"
        f"💰 **Taxminiy narxi:**\n**{format_sum(min_price)} — {format_sum(max_price)}**\n\n"
        f"Yana hisoblash uchun /start bosing."
    )

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("/start")

    bot.send_message(chat_id, result_text, parse_mode="Markdown", reply_markup=markup)

    try:
        user_link = f"@{message.from_user.username}" if message.from_user.username else message.from_user.first_name
        bot.send_message(
            ADMIN_ID,
            f"🔔 **Yangi telefon baholandi!**\nMijoz: {user_link}\n" + result_text,
            parse_mode="Markdown"
        )
    except Exception:
        pass


bot.infinity_polling()
