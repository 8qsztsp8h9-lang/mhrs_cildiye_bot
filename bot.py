import telebot
import requests
from bs4 import BeautifulSoup
from config import BOT_TOKEN, MHRS_URL

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Merhaba! MHRS randevu botuna hoşgeldiniz. Randevunuzu almak için /randevu yazın.")

@bot.message_handler(commands=['randevu'])
def check_randevu(message):
    bot.reply_to(message, "MHRS sisteminden randevu kontrol ediliyor...")
    try:
        response = requests.get(MHRS_URL)
        if response.status_code == 200:
            bot.reply_to(message, "MHRS sitesi erişilebilir.")
        else:
            bot.reply_to(message, "MHRS sitesine erişilemiyor.")
    except Exception as e:
        bot.reply_to(message, f"Hata oluştu: {e}")

bot.infinity_polling()
