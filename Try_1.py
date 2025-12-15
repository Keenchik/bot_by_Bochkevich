import pytz
import datetime
import telebot
import random
from telebot import types
from datetime import datetime
from pytz import timezone
from one import fun

script = [ '👋 Привет! Я твой бот помощник!', 'Мой создатель меня научил:', '1.Показывать расписание на текущий день', '2.Показывать расписание по дням недели на выбор', '3.Показывать расписание по выбрной дате', 'Я думаю что это ещё не все функции, и в скоре будет обновление', 'Я относительно молодой бот👶, и у меня бывают баги, лаги и сбои😔, по этому сильно не сердись на меня, я очень стараюсь быть полезным!☺️', 'Если у тебя есть вопросы по моей работе, пожелания к моему функцианалу, или ты нашёл ошибку, то мой создатель с радостью тебя выслушает вот тут: https://t.me/Project_Comment_bot', '‼️‼️‼️ Мой проект работает за счёт платного хостинга, работу которого я оплатил на месяц. Самому платить за хостинг мне не выгодно. Поэтому я буду вынужден прекратить заниматься этим проектом, а также остановить его работу 12.05.2024. Ты можешь предотвраить это, так как я оставляю реквизиты (+79245827367 Тинькофф, Сбер), по которым ты можешь отправить донат, который пойдёт на оплату хостинга и развитие данного сервиса.', 'Ну что, начём?', 'Для начала моей работы выберите группу', 'Кстати кнопка "/start" отвечает за мою перезагрузку, используй её, чтобы начать сначала']
sand = ['Всегда рад помочь)', 'всегда к вашим услугам)', 'С нетерпением жду новой встречи)', 'Всегда готов помогать)', 'Мой создатель счастлив, если я полезен']
monday1 = [' 8:15-9:45', 'Окно', '9:55-11:25','Информатика', '443','11:55-13:25','Информатика', '443']
tuesdayone1 = ['8:15-9:45', 'Химия', '212', '9:55-11:25', 'Физика', '309']
tuesdaytwo1 = ['8:15-9:45', 'Обществознание', '306', '9:55-11:25', 'Физика', '309']
wednesdayone1 = ['8:15-9:45', 'Введение в специальность', '309','9:55-11:25','Математика', '309', '11:55-13:25', 'Математика', '304', '13:35-15:05', 'Введение в специальность', '203'  ]
wednesdaytwo1 = ['8:15-9:45', 'Окно', '9:55-11:25', 'Математика', '309', '11:55-13:25', 'Математика', '304', '13:35-15:05', 'Введение в специальность', '203']
thursdayone1 = ['8:15-9:45', 'Обществознание', '306', '9:55-11:25','Русский язык', '408']
thursdaytwo1 = ['8:15-9:45', 'Окно', '9:55-11:25', 'Окно', '11:55-13:25', 'Русский язык', '408', '13:35-15:05', 'Русский язык', '408' , '15:15-16:45', 'Русский язык', '319']
fridayone1 = [' 8:15-9:45', 'Окно', '9:55-11:25', 'Окно', '11:55-13:25', 'Иностранный язык', '206', '13:35-15:05', 'Математика', '203', '15:15-16:45', 'Математика', '309']
saturday1 = ['8:15-9:45', 'ОБЖ', '306', '9:55-11:25', 'Физика', '309', '11:55-13:25', 'Физическая культура', 'С/З']

a = 0
c = 0

Tokyo = timezone('Asia/Tokyo')
date = datetime.now(Tokyo) #определяет дату
dt = date.strftime('%a') #конвертирует дату  
dt2 = date.strftime('%W')
dt2 = int(dt2)

        
def wait_for_action(a) :
    while True:
        if a == 1:
            break            
        elif a == 2:
            break
                
        elif a == 3:
            break
        
bot=telebot.TeleBot('6978144395:AAHJZ_7obPIy3nnwMgZ1Q-9kaPvBaXheCLU')

@bot.message_handler(commands=['start'])

def stsrt(message):
    
    global a, dt, dt2
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('1')
    btn2 = types.KeyboardButton('2')
    btn3 = types.KeyboardButton('3')
    btn4 = types.KeyboardButton('4')
    btn5 = types.KeyboardButton('5')
    btn6 = types.KeyboardButton('6')
    btn7 = types.KeyboardButton('7')
    btn8 = types.KeyboardButton('8')
    btn9 = types.KeyboardButton('9')
    btn10 = types.KeyboardButton('10')
    btn11 = types.KeyboardButton('11')
    btn12 = types.KeyboardButton('12')
    btn13 = types.KeyboardButton('13')
    btn14 = types.KeyboardButton('14')
    btn15 = types.KeyboardButton('15')
    btn16 = types.KeyboardButton('/start')
    
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn10, btn11, btn12, btn13, btn14, btn15, btn16)
    bot.send_message(message.from_user.id, ('\n'.join(script)),  reply_markup=markup)
    

    
@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    global group, func, weekn, days, a
    # group = None
    # func = None
    # weekn = None
    # days = None
    

    if message.text == '1':
        group = message.text
        
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Расписание на сегодня')
        btn2 = types.KeyboardButton('Расписание на завтра')
        btn3 = types.KeyboardButton('Расписание на другой день')
        btn4=types.KeyboardButton('Расписание по числам')
        btn5 = types.KeyboardButton('Спасибо!')
        btn6 = types.KeyboardButton('/start')
    
        markup.add(btn1, btn2, btn3, btn4,  btn5, btn6)
        bot.send_message(message.from_user.id, 'Выберете, что вы хотите посмотреть', reply_markup=markup) 
         
        
        
    # elif message.text == 'Понедельник' or message.text == 'Вторник' or message.text == 'Среда' or message.text == 'Четверг' or message.text == 'Пятница' or message.text == 'Суббота':
    #     days = message.text
        
    #     if message.text == 'Понедельник' or message.text == 'Вторник' or message.text == 'Среда' or message.text == 'Четверг' or message.text == 'Пятница' or message.text == 'Суббота':
    #         a = 2  

    
    elif message.text == 'Расписание на сегодня'  or message.text == 'Расписание по числам' or message.text == 'Расписание на завтра':
        func = message.text
        
        if message.text == 'Расписание на сегодня' or message.text == 'Расписание на завтра':
            a = 1
            
        elif message.text == 'Расписание по числам':
            a = 3
            
    # elif message.text == 'Понедельник' or message.text == 'Вторник' or message.text == 'Среда' or message.text == 'Четверг' or message.text == 'Пятница' or message.text == 'Суббота':
    #     days = message.text
        
        # if message.text == 'Понедельник' or message.text == 'Вторник' or message.text == 'Среда' or message.text == 'Четверг' or message.text == 'Пятница' or message.text == 'Суббота':
        #     a = 2  
                    
    elif message.text == 'Расписание на другой день':
        func = message.text 
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Первая') 
        btn2 = types.KeyboardButton('Вторая')
        btn3 = types.KeyboardButton('Спасибо!') 
        btn4 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4 )
        bot.send_message(message.from_user.id, 'Номер недели', reply_markup=markup)
        
    elif message.text ==  'Первая' or message.text == 'Вторая':
        
        weekn = message.text   
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Понедельник')
        btn2 = types.KeyboardButton('Вторник')
        btn3 = types.KeyboardButton('Среда')
        btn4 = types.KeyboardButton('Четверг')
        btn5 = types.KeyboardButton('Пятница')
        btn6 = types.KeyboardButton('Суббота')
        btn7 = types.KeyboardButton('Спасибо!')
        btn8 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выберете день', reply_markup=markup)
        
    elif message.text == 'Понедельник' or message.text == 'Вторник' or message.text == 'Среда' or message.text == 'Четверг' or message.text == 'Пятница' or message.text == 'Суббота':
            days = message.text
            a = 2 
    wait_for_action(a)
    match group :
        
        case '1':
            # wait_for_action(a)
            if a == 1:
                result = fun(func, weekn = None, days = None, result = None )
                bot.send_message(message.from_user.id, ('\n'.join (result)), parse_mode='Markdown')
                func = None
            elif a == 2:
                result = fun(weekn, days, func, result = None,)
                bot.send_message(message.from_user.id, ('\n'.join (result)), parse_mode='Markdown')
        # case '2':
                
        # case '3':
        # case '4':
        # case '5':
        # case '6':
        # case '6':
        # case '7':
        # case '8':
        # case '9':
        # case '10':
        # case '11':
        # case '12':
        # case '13':
        # case '14':
        # case '15':

        

bot.polling(none_stop=True, interval=0) 