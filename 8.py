import random
import vk_api
from random import choice, randrange
from vk_api.longpoll import VkLongPoll,VkEventType


vk_session = vk_api.VkApi(token=TOKEN)
LongPoll = VkLongPoll(vk_session)
vk=vk_session.get_api()
vars = ['камень','ножницы','бумага']

for event in LongPoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text.lower() in vars:
        if event.from_user:
            user = event.text.lower()
            bot = choice(vars)
            vk.messages.send(user_id=event.user_id,message= choice(vars),random_id=randrange(1,100000))
            out =''

            if bot =='ножницы':
               if user == 'ножницы':
                   out ='ничья'
               elif user == 'бумага':
                   out='ты проиграл'
               else:
                   out='ты выиграл'

            if bot == 'камень':
                if user == 'камень':
                         out ='ничья'
                elif user == 'ножницы':
                       out='ты прогирал'
                else:
                       out='ты выиграл'

            if bot == 'бумага':
                if user == 'бумага':
                         out ='ничья'
                elif user == 'камень':
                       out='ты прогирал'
                else:
                       out='ты выиграл'
                   
                   
                   

            vk.messages.send(user_id=event.user_id,message=out,random_id=randrange(1,1000000))
