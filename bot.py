import telebot

# -------------------
# اطلاعات ربات
TOKEN = "7549263082:AAHDbxvPP0Ataih9bYMufhXQIYt3OIJzPHY"
CHANNEL_ID = "-1002795791922"
# -------------------

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! 👋 این ربات متصل به کانال شماست.")

@bot.message_handler(content_types=['text', 'photo', 'document', 'video'])
def forward_to_channel(message):
    try:
        bot.forward_message(CHANNEL_ID, message.chat.id, message.message_id)
        bot.reply_to(message, "✅ پیام به کانال فرستاده شد.")
    except Exception as e:
        bot.reply_to(message, f"❌ خطا: {e}")

print("ربات فعال شد ✅")
bot.polling(none_stop=True)
