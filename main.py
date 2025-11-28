import telebot
from secret import *
from modules.TaskManager import TaskManager

bot = telebot.TeleBot(TOKEN)
manager = TaskManager('data.json')

cache = {}


@bot.message_handler(commands=['start'])
def send_message(message):
    bot.send_message(message.chat.id, 'R')


@bot.message_handler(commands=['create_task', 'task'])
def create_task(message):
    try:
        chat_id = message.chat.id
        cache[str(chat_id)] = {}
        msg = bot.reply_to(message, 'Введите название задачи')
        bot.register_next_step_handler(msg, process_name)
    except Exception as e:
        bot.reply_to(message, 'упс ошибка')


def process_name(message):
    try:
        chat_id = message.chat.id
        cache[str(chat_id)]['name'] = message.text
        msg = bot.reply_to(message, 'Введите описание задачи')
        bot.register_next_step_handler(msg, process_desc)
    except Exception as e:
        bot.reply_to(message, 'ошибочка')


def process_desc(message):
    try:
        chat_id = message.chat.id
        cache[str(chat_id)]['desc'] = message.text
        manager.create_task(str(chat_id), cache[str(chat_id)]['name'], cache[str(chat_id)]['desc'])
        manager.save_file()
        bot.reply_to(message, 'Задача успешно добавлена!')
    except Exception as e:
        bot.reply_to(message, 'что-то не так')


@bot.message_handler(commands=['show_tasks', 'show'])
def show_task(message):
    bot.send_message(message.chat.id, manager.get_tasks_in_str(str(message.chat.id)))


bot.infinity_polling()
