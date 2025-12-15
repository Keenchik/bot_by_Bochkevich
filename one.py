import pytz
import datetime
from datetime import datetime
from pytz import timezone


def fun(func, weekn, days, result)  :
    monday=['8:15-9:45', 'Окно', '9:55-11:25', 'Информатика', '443', '11:55-13:25', 'Информатика', '443']
    tuesdayone=['8:15-9:45', 'Химия', '212', '9:55-11:25', 'Физика', '309', '11:55-13:25', 'Введение в специальность', '203']
    tuesdaytwo=['8:15-9:45', 'Обществознание', '306', '9:55-11:25', 'Физика', '309', '11:55-13:25', 'Введение в специальность', '203']
    wednesdayone=['8:15-9:45', 'Введение в специальность', '309', '9:55-11:25', 'Математика', '309', '11:55-13:25', 'Иностранный язык', '306']
    wednesdaytwo=['8:15-9:45', 'Окно', '9:55-11:25', 'Математика', '309', '11:55-13:25','Иностранный язык', '306']
    thursday=['8:15-9:45', 'Окно', '9:55-11:25', 'Математика', '408', '11:55-13:25', 'Русский язык', '408']
    fridayone=[' 8:15-9:45', 'Окно', '9:55-11:25', 'Окно', '11:55-13:25', 'Математика', '203', '13:35-15:05', 'Русский язык', '206', '15:15-16:45', 'Математика', '309']
    fridaytwo=['8:15-9:45', 'Окно', '9:55-11:25', 'Обществознание', '408', '11:55-13:25', 'Математика', '203', '13:35-15:05', 'Русский язык', '206', '15:15-16:45', 'Математика', '309']
    saturday=['8:15-9:45', 'ОБЖ', '306', '9:55-11:25', 'Физическая культура', 'С/З', '11:55-13:25', 'Физика', '309']
    
    result =[]
    
    Tokyo = timezone('Asia/Tokyo')
    date = datetime.now(Tokyo) #определяет дату
    dt = date.strftime('%a') #конвертирует дату  
    dt2 = date.strftime('%W')
    dt2 = int(dt2)

    match func:
        case 'Расписание на сегодня':
        
            if dt2 % 2 == 0 :
                match dt:
                    case 'Mon':    
                        result = monday
                    case 'Tue':
                        result =  tuesdaytwo 
                    case 'Wed':
                        result = wednesdaytwo
                    case 'Thu':
                        result = thursday
                    case 'Fri':
                        result = fridaytwo
                    case 'Sat': 
                        result = saturday
                    case 'Sun':
                        result = 'Сегодня нет пар!!!'
                        
                
                
            elif  dt2 % 2 != 0 :    
                    
                match dt:
                    case 'Mon':    
                        result = monday
                    case 'Tue':
                        result =  tuesdayone 
                    case 'Wed':
                        result = wednesdayone
                    case 'Thu':
                        result = thursday
                    case 'Fri':
                        result = fridayone
                    case 'Sat': 
                        result = saturday
                    case 'Sun':
                        result = ['Сегодня нет пар!!!', ' ' ]   
        
        
        
        case 'Расписание на завтра':
                
            
            if dt2 % 2 == 0 :
                match dt:
                    case 'Mon':    
                        result = tuesdaytwo 
                    case 'Tue':
                        result =  wednesdaytwo 
                    case 'Wed':
                        result = thursday
                    case 'Thu':
                        result = fridaytwo
                    case 'Fri':
                        result = saturday
                    case 'Sat': 
                        result = 'Сегодня нет пар!!!'
                    case 'Sun':
                        result = monday
                        
                
                
            elif  dt2 % 2 != 0 :    
                    
                match dt:
                    case 'Mon':    
                        result = tuesdayone 
                    case 'Tue':
                        result =  wednesdayone 
                    case 'Wed':
                        result = thursday
                    case 'Thu':
                        result = fridayone
                    case 'Fri':
                        result = saturday
                    case 'Sat': 
                        result = ['Сегодня нет пар!!!', ' ' ]
                    case 'Sun':
                        result = monday                                      
            
                                                            
        case 'Расписание на другой день':
                    
           
                    
                    
                    
            if weekn == 'Первая' : 
                    
               
                match days:
                    case 'Понедельник':
                        result = monday
                        
                    case 'Вторник':
                        result = tuesdayone
                        
                    case 'Среда':
                        result = wednesdayone
                        
                    case 'Четверг':
                        result = thursday
                        
                    case 'Пятница':
                        result = fridayone
                        
                    case 'Суббота':
                        result = saturday
                    
                
                    
                    
                    
            elif weekn == 'Вторая' :
                    
           
                    match days:
                        case 'Понедельник':
                            result = monday
                            
                        case 'Вторник':
                            result = tuesdaytwo
                            
                        case 'Среда':
                            result = wednesdaytwo
                            
                        case 'Четверг':
                            result = thursday
                            
                        case 'Пятница':
                            result = fridaytwo
                            
                        case 'Суббота':
                            result = saturday
                    
            
                        
                        
            
        
            
    # def dat(message):
        
    #             number = message.text
    #             number = datetime.strptime(number,'%d.%m.%Y')
    #             dt3 = number.strftime('%a') #конвертирует дату
    #             dt4 = number.strftime('%W')
    #             dt4 = int(dt4) 
                
    #             if a == 2:
    #                 if dt4 % 2 == 0 :
                                
    #                     if dt3 == 'Mon':
    #                         bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                                    
    #                     elif dt3 =='Tue':
    #                         bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(tuesdaytwo)), parse_mode='Markdown')#Fix
                                    
    #                     elif dt3 =='Wed':
    #                         bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(wednesdaytwo)), parse_mode='Markdown')#Fix  
                                
    #                     elif dt3 == 'Thu' :
    #                         bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                                    
    #                     elif dt3 == 'Fri' :
    #                         bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(fridaytwo)), parse_mode='Markdown')# Fix
                                    
    #                     elif dt3 == 'Sat' :
    #                         bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
                            
    #                     elif dt3 =='Sun':
    #                         bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown') 
                        
    #                 if  dt4 % 2 != 0 :    
                                
    #                     if dt3 == 'Mon':
    #                         bot.send_message(message.from_user.id, 'Понедельник', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(monday)), parse_mode='Markdown')
                                    
    #                     elif dt3 =='Tue':
    #                         bot.send_message(message.from_user.id, 'Вторник', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(tuesdayone)), parse_mode='Markdown')#Fix
                                    
    #                     elif dt3 =='Wed':
    #                         bot.send_message(message.from_user.id, 'Среда', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(wednesdayone)), parse_mode='Markdown')#Fix  
                                    
    #                     elif dt3 == 'Thu' :
    #                         bot.send_message(message.from_user.id, 'Четверг', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(thursday)), parse_mode='Markdown')
                                    
    #                     elif dt3 == 'Fri' :
    #                         bot.send_message(message.from_user.id, 'Пятница', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id, ('\n'.join(fridayone)), parse_mode='Markdown')# Fix
                                    
    #                     elif dt3 == 'Sat' :
    #                         bot.send_message(message.from_user.id, 'Суббота', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id,('\n'.join(saturday)), parse_mode='Markdown')
    #                     elif dt3 =='Sun':
    #                         bot.send_message(message.from_user.id, 'Воскресенье', parse_mode='Markdown')
    #                         bot.send_message(message.from_user.id, 'Сегодня нет пар!!!', parse_mode='Markdown')`
    return result