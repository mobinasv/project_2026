import telebot
import base
import app_api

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



@bot.message_handler(commands=['movie'])
def get_movie_step_one(message):
    msg = bot.send_message(message.chat.id, text= 'نام فیلم مورد نظر را وارد کنید')
    bot.register_next_step_handler(msg, get_movie_info)


def get_movie_info(message):
    movie_name = message.text
    result = app_api.get_movie_info_by_name(movie_name)
    title = result[0]
    year = result[1]
    country = result[2]
    imdb_rate = result[3]
    info = f' title : {title}\n year : {year}\n country :{country}\n imdb_rate:{imdb_rate}'
    bot.send_message(message.chat.id, text=info)


@bot.message_handler(func = lambda message:True)
def answer_to_all(message):

    if message.text == 'تماس با ما':
        mobile = "0098989898"
        email = "support@gmail.com"
        info = f'mobie :{mobile} , email : {email}'
        bot.send_message(message.chat.id, text = info)

    elif message.text == 'درباره ما':
        bot.send_message(message.chat.id, 'ما یک گزوه اموزشی هستیم')

    elif message.text == 'بازگشت' :
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text ='بازگشت به منوی اصلی',
                         reply_markup=markup)


if __name__ == '__main__':
    bot.infinity_polling()













