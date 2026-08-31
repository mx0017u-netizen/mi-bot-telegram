TOKEN = "8753346608:AAEDSadnJLQ_ffvuGntS7lgSCYbFWUjQFJw"
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()
    btn_foto = InlineKeyboardButton("📁 Ver Foto de Termux", callback_data="enviar_foto")
    markup.add(btn_foto)
    bot.reply_to(message, "¡Hola! Presiona el botón para recibir la foto:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "enviar_foto")
def callback_query(call):
    try:
        with open('mi_foto.jpg', 'rb') as photo:
            bot.send_photo(call.message.chat.id, photo, caption="¡Aquí tienes la foto!")
    except Exception as e:
        bot.send_message(call.message.chat.id, "No se encontró el archivo mi_foto.jpg.")

bot.polling()
