import telebot
import requests
TOKEN ='8854782160:AAG-6_DLi979IJHJhpdEGiNxW-1iAapJJe8'
bot = telebot.TeleBot(TOKEN)
#Crypto ဈေးနှုန်းယူသည့် Function (Bitcoin, Ethereum, Solana)
def get_crypto_prices():
    try:
        url =https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd"
        response = requests.get(url).json()
        btc = response['bitcoin']['usd']
        eth = response['ethereum']['usd']
        sol = response['solana']['usd']
        return (
            "🪙 **Crypto Market Rates (USD)**\n"
            "-----------------------------------\n"
            f"• **BTC (Bitcoin):** ${btc:,}\n"
            f"• **ETH (Ethereum):** ${eth:,}\n"
            f"• **SOL (Solana):** ${sol:,}"
        )
    except Exception as e:
        return "⚠️ Crypto ဈေးနှုန်းများ ယူ၍မရသေးပါ။ ခဏအကြာမှ ပြန်စမ်းကြည့်ပါ။"
#Currency (Thai Baht, SGD, JPY, EUR) ဈေးနှုန်းယူသည့် Function
def get_forex_prices():
    try:
        url ="https://open.er-api.com/v6/latest/USD"
        response = requests.get(url).json()
        thb = response['rates']['THB']
        sgd = response['rates']['SGD']
        jpy = response['rates']['JPY']
        eur = response['rates']['EUR']
        return (
            "💵 **Global Exchange Rates (Base: 1 USD)**\n"
            "-----------------------------------\n"
            f"• **THB (Thai Baht):** {thb:.2f} ฿\n"
            f"• **SGD (Singapore Dollar):** {sgd:.2f} $\n"
            f"• **JPY (Japanese Yen):** {jpy:.2f} ¥\n"
            f"• **EUR (Euro):** {eur:.2f} €"
        )
   except Exception as e:
       return "⚠️ ငွေလဲနှုန်းများ ယူ၍မရသေးပါ။ ခဏအကြာမှ ပြန်စမ်းကြည့်ပါ။"
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "✨ **Welcome to Global Market Tracker & VIP Signal Bot!** ✨\n\n"
        "အောက်ပါ Command များကို နှိပ်၍ စေခိုင်းနိုင်ပါတယ် -\n\n"
        "📈 /crypto - BTC, ETH, SOL ဈေးနှုန်းများ ကြည့်ရန်\n"
        "🔱 /forex - Thai Baht နှင့် အခြား နိုင်ငံခြားငွေလဲနှုန်းများ ကြည့်ရန်\n"
        "💎 /vip - VIP Group သို့ ဝင်ရောက်ရန် Wallet လိပ်စာများ"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown") 
@bot.message_handler(commands=['crypto'])
def crypto_command(message):
    msg = get_crypto_prices()
    bot.reply_to(message, msg, parse_mode="Markdown")
@bot.message_handler(commands=['vip'])
def vip_command(message):
    vip_text = (
        "💎 **Join VIP Channel / Premium Signals**\n\n"
        "လစဉ်ကြေး: **10 USDT**\n\n"
        "ကျေးဇူးပြု၍ အောက်ပါ Crypto Wallet များထဲမှ အဆင်ပြေရာသို့ ငွေလွှဲပေးပါ -\n\n"
        "1️⃣ **Binance / BEP20 (USDT/BNB):**\n"
        "`0x6C7D737a0AA8bcf766166fdF41A5d315aD5459E8`\n\n"
        "2️⃣ **Phantom (Solana Network):**\n"
        "`25Zqf7pxTiMpbKQ3GLEammyQzfqFNatutEQjbGistutw`\n\n"
        "3️⃣ **MetaMask (EVM / BNB Chain / ETH):**\n"
        "`0x9c88Fa63849504C1208399Ed028949B7B59FF67c`\n\n
        "📲 **ငွေလွှဲပြီးပါက Transaction Hash သို့မဟုတ် Screenshot ကို Bot ထံ စာပို့ပေးပါခင်ဗျာ။**"
    )
    bot.reply_to(message, vip_text, parse_mode="Markdown")
 print("Bot is starting successfully...")
 bot.infinity_polling()
