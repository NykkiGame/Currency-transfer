from currency_converter import CurrencyConverter
import telebot

bot = telebot.TeleBot('8159833149:AAHKQxSjEkVjCQ8a4ditW5AVVTRzqCBOw_g')
res = CurrencyConverter()
users = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'Hello guy! I am bot from валюты')
    bot.send_message(message.chat.id, 'How much money do you have to convert: ')
    bot.register_next_step_handler(message, loh)

def loh(message):
    global users
    id = message.chat.id
    try:
        dollars = int(message.text)
        users[id]=[dollars]
        markup = telebot.types.InlineKeyboardMarkup()
        but_1 = telebot.types.InlineKeyboardButton('USD/EUR', callback_data='USD/EUR')
        but_2 = telebot.types.InlineKeyboardButton('KRW/DKK', callback_data='KRW/DKK')
        drug_par = telebot.types.InlineKeyboardButton('Другая пара', callback_data='else')
        but_3 = telebot.types.InlineKeyboardButton('KRW/CNY', callback_data='KRW/CNY')
        but_4 = telebot.types.InlineKeyboardButton('RUB/USD', callback_data='RUB/USD')
        but_5 = telebot.types.InlineKeyboardButton('USD/CNY', callback_data='USD/CNY')
        markup.add(but_1, but_2, drug_par, but_3, but_4, but_5)
        bot.send_message(message.chat.id, 'Выберите пару или создайте свою пару', reply_markup=markup)
    except ValueError:
        bot.send_message(message.chat.id, 'Введите свою сумму денег цифрами.')
        bot.register_next_step_handler(message, loh)

@bot.callback_query_handler(func=lambda sa: True)
def viz(callback):
    id = callback.message.chat.id
    dollars = users[id][0]
    if callback.data != 'else':         
        val = callback.data.split('/')
        try:
            result = res.convert(users[id][0], val[0], val[1])
            message_text = f"За {users[id][0]} {val[0]} вы получите {round(result, 2)} {val[1]}."
            bot.send_message(callback.message.chat.id, message_text)
        except:
            bot.send_message(callback.message.chat.id, '❌ Ошибка. Попробуйте еще раз ❌')
    else:
        bot.send_message(callback.message.chat.id, 'Введите пару валют. Например: ***/*** ')
        bot.register_next_step_handler(callback.message, para)

def para(message):
    id = message.chat.id
    dollars = users[id][0]
    val = message.text.split('/')
    BEAR = res.convert(dollars, val[0], val[1])
    users[id]=[dollars, val, BEAR] 
    if len(users[id][1]) != 2:
        bot.send_message(message.chat.id, '❌ Вы неверно ввели количество валют. Пожалуйста, введите пару валют как ***/***. ❌')
        bot.register_next_step_handler(message, para)

    try:
        users[id][2] = res.convert(users[id][0], users[id][1][0], users[id][1][1])
        message_text = f"За {dollars} {val[0]} вы получите {round(users[id][2], 2)} {users[id][1][1]}."
        bot.send_message(message.chat.id, message_text)
    except:
        bot.send_message(message.chat.id, '❌ Вы неправильно ввели валюты. Вводите их большими буквами. Например: USD/EUR ❌')
        bot.register_next_step_handler(message, para)

bot.polling(none_stop=True, interval=0)