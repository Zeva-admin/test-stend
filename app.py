import telebot

# Твой токен здесь
bot = telebot.TeleBot("8243003243:AAFQ8vrUU9UTp2TUM1CrD1GbC7UtdES5oqo")

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "привет")

bot.polling(none_stop=True)
