

import  telebot

TOKEN ="8377181911:AAFKmVcaNDgGHyNRoLUPUCCMo21ZdNAKmUo

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
   bot.send_message(message.chat.id, "Salom!
Test bot ishga tushdi 🚀") 

bot.polling()
