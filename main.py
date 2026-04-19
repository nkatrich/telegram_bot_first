import telebot
from config import TOKEN


bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def show_msg(message):
    bot.reply_to(message, 'Hello there')


@bot.message_handler(commands=['help'])
def show_help(message):
    bot.reply_to(message, 'Help')

bot.polling()