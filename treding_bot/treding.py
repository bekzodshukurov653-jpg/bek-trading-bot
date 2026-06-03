import telebot
import google.generativeai as genai
from PIL import Image
import io

# --- TOKENDARNI JOYLASHTIRING ---
TELEGRAM_TOKEN = "8232163791:AAGjPtOnBxpHyLueTOrfKXXUDNx_Qwr4T9A"
GEMINI_API_KEY = "AQ.Ab8RN6LIJT7gO4n0gucpSAQ0oORUt4On-e4mnr2l7Vmk4OizmA"
# ---------------------------------------------

# AI modelini sozlash
genai.configure(api_key=GEMINI_API_KEY)

# Botni sozlash
bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "Salom! Men XAUUSD (Oltin) bozori bo'yicha professional tahlilchi botman. 📊🤖\n\n"
        "Menga grafik skrinshotini yuboring. Men uni texnik tahlil qilib, aniq BUY, SELL yoki KUTISH setupini chiqarib beraman."
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(content_types=['photo'])
def handle_screenshot(message):
    status_message = bot.reply_to(message, "⏳ Grafik qabul qilindi. AI tahlil qilmoqda, iltimos kuting...")
    
    try:
        # 1. Telegramdan rasmni yuklab olish
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        
        # Rasmni PIL Image formatiga o'tkazish
        image = Image.open(io.BytesIO(downloaded_file))
        
        # 2. AI uchun qat'iy prompt
        prompt = (
            "Siz professional XAUUSD (Oltin) treyderisiz. Senga foydalanuvchi grafik skrinshotini yubordi.\n\n"
            "1-QADAM: Rasmni yaxshilab tekshiring. Agar rasm xira bo'lsa, o'ng yoki pastki tomondagi narx o'qlari (skala) ko'rinmasa, yoki unda shamlar (candles) juda kam bo'lib tahlil qilish imkonsiz bo'lsa, FAQAT ushbu gapni qaytaring:\n"
            "'❌ Skrinshot sifatsiz yoki unda narxlar yaxshi ko'rinmayapti. Iltimos, grafikni aniqroq, narx o'qlari va shamlar yaqqol ko'rinadigan qilib qayta yuboring.'\n\n"
            "2-QADAM: Agar rasm sifatli va aniq bo'lsa, grafikni texnik tahlil qiling va ikkilanmasdan, qat'iy ravishda FAQAT quyidagi formatda javob bering (o'zbek tilida):\n\n"
            "📊 XAUUSD ANIQ SETUP:\n\n"
            "🔹 AMAL: [BUY, SELL yoki KUTISH so'zlaridan birini yozing]\n"
            "🔹 KIRISH ORALIG'I: [Narx oralig'i]\n"
            "🔹 TAKE PROFIT (TP): [Aniq narx]\n"
            "🔹 STOP LOSS (SL): [Aniq narx]\n\n"
            "📝 QISQA ASOS: [Nega bu qarorga kelganingizni grafikdagi holatga qarab 1 ta qisqa gap bilan tushuntiring.]"
        )
        
        # 3. Gemini modelidan foydalanamiz (Xatolik yo'qotildi)
        ai_model = genai.GenerativeModel('gemini-2.5-flash')
        response = ai_model.generate_content([prompt, image])
        
        # Javobni yuborish
        bot.delete_message(message.chat.id, status_message.message_id)
        bot.reply_to(message, response.text)
        
    except Exception as e:
        print(f"🛑 Xatolik: {e}")
        bot.delete_message(message.chat.id, status_message.message_id)
        bot.reply_to(message, f"⚠️ Tahlil paytida xatolik yuz berdi. Sababi: {str(e)[:100]}")

print("Bot muvaffaqiyatli ishga tushdi...")
bot.infinity_polling()


# ... sizning hozirgi funksiyalaringiz va kodlaringiz ...

# 1. Buni o'sha berilgan kod ichidan nusxalab oxiriga qo'yasiz:
import os
from threading import Thread
from flask import Flask

app = Flask('')

@app.route('/')
def home():
    return "Bot ishlayapti!"

def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

# Serverni fonda yoqamiz
Thread(target=run).start()


# 2. Bu esa sizning botingizni ishga tushiradigan oxirgi qatoringiz:
bot.infinity_polling()