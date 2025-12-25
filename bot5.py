
import telebot
from telebot import types

TOKEN = "8575880970:AAGNIpNiEJXML4ZKVyrBIMiyEqJ9nSVnCrs"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Okurmen IT')
    btn2 = types.KeyboardButton('Адреса и контакты')
    markup.add(btn1,btn2)
    bot.send_message(message.chat.id, "Добро пожаловать, нажмите любую кнопку: ", reply_markup=markup)
@bot.message_handler(func=lambda message: True)
def reply(message):
    if message.text == 'Okurmen IT':
        photo = open("images.jpg", 'rb')
        bot.send_photo(message.chat.id, photo)
        bot.send_message(message.chat.id, "Okurmen Kids это образовательный центр в Бишкеке, специализирующийся на IT-курсах, английском языке и развитии детей")


    elif message.text == 'Адреса и контакты':
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn1 = types.InlineKeyboardButton(text='Адрес', url="https://2gis.kg/bishkek/geo/70000001093515114")
        photo = open("images (1).jpg", 'rb')
        bot.send_photo(message.chat.id, photo)
        btn2 = types.InlineKeyboardButton(text='Инстаграм',
                                          url="https://www.instagram.com/okurmen_kids?igsh=bjQ5cW9wcW55bm9o")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, "Номер телефона: +996503885502\n"
                                          "Электронная почта: okurmen@gmail.com", reply_markup=markup)

    else:
        bot.send_message(message.chat.id, "Нажмите любую кнопку")

bot.polling()



