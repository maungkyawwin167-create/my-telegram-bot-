import os
import telebot
import requests
from flask import Flask
from threading import Thread
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButtoTOKEN = '8854782160:AAF-xsUsbhUoTYP6VC1UczZLJ5olavSe_RI'
bot = telebot.TeleBot(TOKEN)
REFERRAL_LINK = "https://accounts.binance.com/register?ref=1022069188"
app = Flask('')
@app.route('/')
def home():
  return "Bot is running!"
def run_flask():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
def keep_alive():
  t = Thread(target=run_flask)
  t.start()
@bot.message_handler(commands=['start'])
def start(m):
  markup = InlineKeyboardMarkup()
  btn1 = InlineKeyboardButton("📈 BTC / Crypto Price", callback_data="btc")
  btn2 = InlineKeyboardButton("💵 USD / MMK Exchange Rate", callback_data="usd")
  btn3 = InlineKeyboardButton("🎁 Open Binance Account", url=REFERRAL_LINK)
  markup.add(btn1)
  markup.add(btn2)
  markup.add(btn3)
  welcome_msg = (
    "🇲🇲 မင်္ဂလာပါ! အောက်ပါ ခလုတ်များကို နှိပ်၍ ဈေးနှုန်းများ စစ်ဆေးနိုင်ပါတယ် -\n"
    "🌐 Welcome! Tap below buttons to check prices -"
  )
  bot.reply_to(m, welcome_msg, reply_markup=markup)
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "btc":
        try:
            url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
            data = requests.get(url).json()
            price = round(float(data['price']), 2)
            bot.send_message(call.message.chat.id, f"📊 Live Bitcoin (BTC) Price:\n${price:,} USDT")
        except:
            bot.send_message(call.message.chat.id, "📊 BTC ဈေးနှုန်း ရယူရန် အဆင်မပြေဖြစ်နေပါသည်")
    elif call.data == "usd":
        bot.send_message(call.message.chat.id, "💵 USD to MMK Rate:\n1 USD = 4,500 MMK")
      if __name__ == "__main__":
         keep_alive()
         bot.infinity_polling()
        
      
