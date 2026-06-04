import telebot
import base

bot = telebot.TeleBot(base.token)

print('bot created')

@bot.message_handler(commands=['start'])
def say_hello(message):
    bot.send_message(message.chat.id  , text = 'چی میخوای؟')

@bot.message_handler(commands=['help' , 'contact'])
def support(message):
    bot.reply_to(message, 'در صورت نیاز با ایدی زیر در تماس باشید')


@bot.message_handler(commands=['news'])
def get_news(message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton(text = 'اخبار 1', url ='https://varzesh3.com')
    btn2 = telebot.types.InlineKeyboardButton(text = 'اخبار2', url= 'https://entekhab.ir')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text= "یکی رو انتخاب کن" , reply_markup=markup)



@bot.message_handler(commands=['menu'])
def get_news(message):
    markup = telebot.types.ReplyKeyboardMarkup()
    btn1 = telebot.types.KeyboardButton(text = 'تماس با ما')
    btn2 = telebot.types.KeyboardButton(text = 'درباره ما')
    btn3 = telebot.types.KeyboardButton(text='بازگشت')
    markup.add(btn1, btn2,btn3)
    bot.send_message(message.chat.id, text= "یکی رو انتخاب کن" , reply_markup=markup)


















if __name__ == '__main__':
    bot.infinity_polling()

