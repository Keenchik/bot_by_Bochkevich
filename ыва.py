import pytz
import datetime
import telebot
import random
from telebot import types
from datetime import datetime
from pytz import timezone
a=0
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

monday=['8:15-9:45', 'Окно', '9:55-11:25', 'Информатика', '443', '11:55-13:25', 'Информатика', '443']
tuesdayone=['8:15-9:45', 'Химия', '212', '9:55-11:25', 'Физика', '309', '11:55-13:25', 'Введение в специальность', '203']
tuesdaytwo=['8:15-9:45', 'Обществознание', '306', '9:55-11:25', 'Физика', '309', '11:55-13:25', 'Введение в специальность', '203']
wednesdayone=['8:15-9:45', 'Введение в специальность', '309', '9:55-11:25', 'Математика', '309', '11:55-13:25', 'Иностранный язык', '306']
wednesdaytwo=['8:15-9:45', 'Окно', '9:55-11:25', 'Математика', '309', '11:55-13:25','Иностранный язык', '306']
thursday=['8:15-9:45', 'Окно', '9:55-11:25', 'Математика', '408', '11:55-13:25', 'Русский язык', '408']
fridayone=[' 8:15-9:45', 'Окно', '9:55-11:25', 'Окно', '11:55-13:25', 'Математика', '203', '13:35-15:05', 'Русский язык', '206', '15:15-16:45', 'Математика', '309']
fridaytwo=['8:15-9:45', 'Окно', '9:55-11:25', 'Обществознание', '408', '11:55-13:25', 'Математика', '203', '13:35-15:05', 'Русский язык', '206', '15:15-16:45', 'Математика', '309']
saturday=['8:15-9:45', 'ОБЖ', '306', '9:55-11:25', 'Физическая культура', 'С/З', '11:55-13:25', 'Физика', '309']



Tokyo = timezone('Asia/Tokyo')
date = datetime.now(Tokyo) #определяет дату
dt = date.strftime('%a') #конвертирует дату  
dt2 = date.strftime('%W')
dt2 = int(dt2)

bot=telebot.TeleBot('6978144395:AAHJZ_7obPIy3nnwMgZ1Q-9kaPvBaXheCLU')

@bot.message_handler(commands=['start'])
def stsrt(message):
    global a 
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('ИС232')
    btn2 = types.KeyboardButton('ИС231')
    btn3 = types.KeyboardButton('/start')
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.from_user.id, ('\n'.join(script)),  reply_markup=markup)
    
@bot.message_handler(content_types=['text'])
def get_text_messages(message): 
    
    
    global a
    if message.text == 'ИС232':
        
        a=2 
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Расписание на сегодня')
        btn2 = types.KeyboardButton('Расписание на завтра')
        btn3 = types.KeyboardButton('Расписание на другой день')
        btn4=types.KeyboardButton('Расписание по числам')
        btn5 = types.KeyboardButton('Спасибо!')
        btn6 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4,  btn5, btn6)
        bot.send_message(message.from_user.id, 'Выберете, что вы хотите посмотреть', reply_markup=markup)
      
    elif message.text == 'Расписание на сегодня':
        
          
        if dt2 % 2 == 0 :
                
            if dt == 'Mon':
                bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                    
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo)), parse_mode='Markdown')#Fix
                    
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo)), parse_mode='Markdown')#Fix  
                    
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                    
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(fridaytwo)), parse_mode='Markdown')# Fix
                    
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,'Сегодня нет пар!!!', parse_mode='Markdown')
            
        elif  dt2 % 2 != 0 :    
                
            if dt == 'Mon':
                bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                    
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(tuesdayone)), parse_mode='Markdown')#Fix
                    
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(wednesdayone)), parse_mode='Markdown')#Fix  
                    
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                    
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone)), parse_mode='Markdown')# Fix
                    
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,'Сегодня нет пар!!!', parse_mode='Markdown')    
     
     
     
    elif message.text == 'Расписание на завтра':
            
          
        if dt2 % 2 == 0 :
                
            if dt == 'Mon':
                bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo)), parse_mode='Markdown')
                    
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo)), parse_mode='Markdown')#Fix
                    
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')#Fix  
                    
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(fridaytwo)), parse_mode='Markdown')
                    
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')# Fix
                    
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,'Завтра нет пар!!!', parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
            
        elif  dt2 % 2 != 0 :    
                
            if dt == 'Mon':
                bot.send_message(message.from_user.id,('\n'.join(tuesdayone)), parse_mode='Markdown')
                    
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(wednesdayone)), parse_mode='Markdown')#Fix
                    
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')#Fix  
                    
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone)), parse_mode='Markdown')
                    
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')# Fix
                    
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,'Сегодня нет пар!!!', parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id, ('\n'.join(monday)), parse_mode='Markdown')                                      
          
                                                        
    elif message.text == 'Расписание на другой день':
                
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Первая') 
        btn2 = types.KeyboardButton('Вторая')
        btn3 = types.KeyboardButton('Спасибо!') 
        btn4 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4 )
        bot.send_message(message.from_user.id, 'Номер недели', reply_markup=markup) 
                
                
                
    elif message.text == 'Первая' : 
                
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
                
    elif message.text == 'Понедельник':
                bot.send_message(message.from_user.id, ('\n'.join(monday)), parse_mode='Markdown')
                    
    elif message.text == 'Вторник':
                bot.send_message(message.from_user.id,  ('\n'.join(tuesdayone)), parse_mode='Markdown')
                        
    elif message.text == 'Среда':
                bot.send_message(message.from_user.id, ('\n'.join(wednesdayone)), parse_mode='Markdown')
                        
    elif message.text == 'Четверг':
                bot.send_message(message.from_user.id, ('\n'.join(thursday)), parse_mode='Markdown')
                        
    elif message.text == 'Пятница':
                bot.send_message(message.from_user.id, ('\n'.join(fridayone)), parse_mode='Markdown')
                        
    elif message.text == 'Суббота':
                    bot.send_message(message.from_user.id, ('\n'.join(saturday)), parse_mode='Markdown')
                
                
                
    elif message.text == 'Вторая' :
                
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Пн')
        btn2 = types.KeyboardButton('Вт')
        btn3 = types.KeyboardButton('Ср')
        btn4 = types.KeyboardButton('Чт')
        btn5 = types.KeyboardButton('Пт')
        btn6 = types.KeyboardButton('Сб')
        btn7 = types.KeyboardButton('Спасибо!')
        btn8 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выберете день', reply_markup=markup)
                
    elif message.text == 'Пн':
        bot.send_message(message.from_user.id, ('\n'.join(monday)), parse_mode='Markdown')
                
    elif message.text == 'Вт':
        bot.send_message(message.from_user.id, ('\n'.join(tuesdaytwo)), parse_mode='Markdown')
                    
    elif message.text == 'Ср':
        bot.send_message(message.from_user.id, ('\n'.join(wednesdaytwo)), parse_mode='Markdown')
                    
    elif message.text == 'Чт':
        bot.send_message(message.from_user.id, ('\n'.join(thursday)), parse_mode='Markdown')
                    
    elif message.text == 'Пт':
        bot.send_message(message.from_user.id, ('\n'.join(fridaytwo)), parse_mode='Markdown')
                    
    elif message.text == 'Сб':
        bot.send_message(message.from_user.id, ('\n'.join(saturday)), parse_mode='Markdown')     
         
                    
                    
           
    elif  message.text == 'ИС231':
        
        a=1
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Рaсписание на сегодня') #a eng
        btn2 = types.KeyboardButton('Рaсписание на завтра') #a eng
        btn3 = types.KeyboardButton('Рaсписание на другой день') #a eng
        btn4=types.KeyboardButton('Расписание по числам')
        btn5 = types.KeyboardButton('Спасибо!') 
        btn6 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
        bot.send_message(message.from_user.id, 'Выберете, что вы хотите посмотреть', reply_markup=markup)
      
    elif message.text == 'Рaсписание на сегодня':
        
         
        if dt2 % 2 == 0 :  
            
            if dt == 'Mon':
                    bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown')
                
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo1)), parse_mode='Markdown')#Fix
                
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo1)), parse_mode='Markdown')#Fix  
                
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(thursdaytwo1)), parse_mode='Markdown')
                
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')# Fix
                
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,'Сегодня нет пар!!!', parse_mode='Markdown')
                   
        elif  dt2 % 2 != 0 :
            if dt == 'Mon':
                    bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown')
                
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(tuesdayone1)), parse_mode='Markdown')#Fix
                
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(wednesdayone1)), parse_mode='Markdown')#Fix  
                
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(thursdayone1)), parse_mode='Markdown')
                
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')# Fix
                
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,'Сегодня нет пар!!!', parse_mode='Markdown') 
          
          
          
    elif message.text == 'Рaсписание на завтра':    
                
        if dt2 % 2 == 0 :  
            
            if dt == 'Mon':
                bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo1)), parse_mode='Markdown')
                
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo1)), parse_mode='Markdown')#Fix
                
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(thursdaytwo1)), parse_mode='Markdown')#Fix  
                
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')
                
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')# Fix
                
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,'Завтра нет пар!!!', parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown')
                   
        elif  dt2 % 2 != 0 :
            if dt == 'Mon':
                    bot.send_message(message.from_user.id,('\n'.join(tuesdayone1)), parse_mode='Markdown')
                
            elif dt =='Tue':
                bot.send_message(message.from_user.id,('\n'.join(wednesdayone1)), parse_mode='Markdown')#Fix
                
            elif dt =='Wed':
                bot.send_message(message.from_user.id,('\n'.join(thursdayone1)), parse_mode='Markdown')#Fix  
                
            elif dt == 'Thu' :
                bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')
                
            elif dt == 'Fri' :
                bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')# Fix
                
            elif dt == 'Sat' :
                bot.send_message(message.from_user.id,'Завтра нет пар!!!', parse_mode='Markdown')
                
            elif dt == 'Sun':
                bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown') 
          
          
    elif message.text == 'Рaсписание на другой день':
                
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Пeрвая') # e eng
        btn2 = types.KeyboardButton('Втoрая') #o eng
        btn3 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3 )
        bot.send_message(message.from_user.id, 'Номер недели', reply_markup=markup) 
        
    elif message.text == 'Пeрвая' : #e eng
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Monday')
        btn2 = types.KeyboardButton('Tuesday')
        btn3 = types.KeyboardButton('Wednesday')
        btn4 = types.KeyboardButton('Thursday')
        btn5 = types.KeyboardButton('Friday')
        btn6 = types.KeyboardButton('Saturday')
        btn7 = types.KeyboardButton('Спасибо!')
        btn8 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выберете день', reply_markup=markup)
    
    
    elif message.text == 'Monday':
         bot.send_message(message.from_user.id, ('\n'.join(monday1)), parse_mode='Markdown')
         
    elif message.text == 'Tuesday':
        bot.send_message(message.from_user.id, ('\n'.join(tuesdayone1)), parse_mode='Markdown')
             
    elif message.text == 'Wednesday':
         bot.send_message(message.from_user.id, ('\n'.join(wednesdayone1)), parse_mode='Markdown')
             
    elif message.text == 'Thursday':
        bot.send_message(message.from_user.id, ('\n'.join(thursdayone1)), parse_mode='Markdown')
             
    elif message.text == 'Friday':
        bot.send_message(message.from_user.id, ('\n'.join(fridayone1)), parse_mode='Markdown')
             
    elif message.text == 'Saturday':
        bot.send_message(message.from_user.id, ('\n'.join(saturday1)), parse_mode='Markdown')
             
    

              
             
    elif message.text == 'Втoрая' : #  o eng
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Mon')
        btn2 = types.KeyboardButton('Tue')
        btn3 = types.KeyboardButton('Wed')
        btn4 = types.KeyboardButton('Thu')
        btn5 = types.KeyboardButton('Fri')
        btn6 = types.KeyboardButton('Sat')
        btn7 = types.KeyboardButton('Спасибо!')
        btn8 = types.KeyboardButton('/start')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выберете день', reply_markup=markup)
    
    elif message.text == 'Mon':
         bot.send_message(message.from_user.id, ('\n'.join(monday1)), parse_mode='Markdown')
         
    elif message.text == 'Tue':
        bot.send_message(message.from_user.id, ('\n'.join(tuesdaytwo1)), parse_mode='Markdown')
             
    elif message.text == 'Wed':
         bot.send_message(message.from_user.id, ('\n'.join(wednesdaytwo1)), parse_mode='Markdown')
             
    elif message.text == 'Thu':
        bot.send_message(message.from_user.id, ('\n'.join(thursdaytwo1)), parse_mode='Markdown')
             
    elif message.text == 'Fri':
        bot.send_message(message.from_user.id, ('\n'.join(fridayone1)), parse_mode='Markdown')
             
    elif message.text == 'Sat':
             bot.send_message(message.from_user.id, ('\n'.join(saturday1)), parse_mode='Markdown')
             
             
    elif message.text == 'Спасибо!':
            bot.send_message(message.from_user.id, (random.choice(sand)), parse_mode='Markdown')
    
    
    elif message.text == 'Расписание по числам' :
        sent = bot.reply_to(message, 'Введите дату в формате ДД.ММ.ГГГГ')
        bot.register_next_step_handler(sent, dat)
    
        
def dat(message):
    
            number = message.text
            number = datetime.strptime(number,'%d.%m.%Y')
            dt3 = number.strftime('%a') #конвертирует дату
            dt4 = number.strftime('%W')
            dt4 = int(dt4) 
            
            if a == 2:
                if dt4 % 2 == 0 :
                            
                    if dt3 == 'Mon':
                        bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                                
                    elif dt3 =='Tue':
                        bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo)), parse_mode='Markdown')#Fix
                                
                    elif dt3 =='Wed':
                        bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo)), parse_mode='Markdown')#Fix  
                            
                    elif dt3 == 'Thu' :
                        bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                                
                    elif dt3 == 'Fri' :
                        bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(fridaytwo)), parse_mode='Markdown')# Fix
                                
                    elif dt3 == 'Sat' :
                        bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
                        
                    elif dt3 =='Sun':
                        bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
                        bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown') 
                      
                if  dt4 % 2 != 0 :    
                            
                    if dt3 == 'Mon':
                        bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                                
                    elif dt3 =='Tue':
                        bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(tuesdayone)), parse_mode='Markdown')#Fix
                                
                    elif dt3 =='Wed':
                        bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(wednesdayone)), parse_mode='Markdown')#Fix  
                                
                    elif dt3 == 'Thu' :
                        bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                                
                    elif dt3 == 'Fri' :
                        bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
                        bot.send_message(message.from_user.id, ('\n'.join(fridayone)), parse_mode='Markdown')# Fix
                                
                    elif dt3 == 'Sat' :
                        bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
                        bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
                    elif dt3 =='Sun':
                        bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
                        bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown')         
                 
                 
                 
            if a == 1: 
                
                if dt4 % 2 == 0 :  
                            
                        if dt3 == 'Mon':
                            bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown')
                                
                        elif dt3 =='Tue':
                            bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo1)), parse_mode='Markdown')#Fix
                                
                        elif dt3=='Wed':
                            bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo1)), parse_mode='Markdown')#Fix  
                                
                        elif dt3 == 'Thu' :
                            bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(thursdaytwo1)), parse_mode='Markdown')
                                
                        elif dt3 == 'Fri' :
                            bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')# Fix
                                
                        elif dt3 == 'Sat' :
                            bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')
                            
                        elif dt3 =='Sun':
                            bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
                            bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown')
                            
                                
                elif  dt4 % 2 != 0 :
                            
                        if dt3 == 'Mon':
                            bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(monday1)), parse_mode='Markdown')
                                
                        elif dt3 =='Tue':
                            bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(tuesdayone1)), parse_mode='Markdown')#Fix
                                
                        elif dt3 =='Wed':
                            bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(wednesdayone1)), parse_mode='Markdown')#Fix  
                                
                        elif dt3 == 'Thu' :
                            bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(thursdayone1)), parse_mode='Markdown')
                                
                        elif dt3 == 'Fri' :
                            bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(fridayone1)), parse_mode='Markdown')# Fix
                                
                        elif dt3 == 'Sat' :
                            bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
                            bot.send_message(message.from_user.id,('\n'.join(saturday1)), parse_mode='Markdown')
                            
                        elif dt3 =='Sun':
                            bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
                            bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown')         
              
              
              
   
        
                      
                

        


        
bot.polling(none_stop=True, interval=0) 