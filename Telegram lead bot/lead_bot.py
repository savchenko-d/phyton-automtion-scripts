import telebot
from telebot import types

TOKEN = "Token"
ADMIN_ID = 1234567890


bot = telebot.TeleBot(TOKEN)

markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
btn = types.KeyboardButton("Submit a request")
markup.add(btn)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(message.chat.id, "Hi! Press the button below", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "Submit a request")    
def start_survey(message):
    user_data = {}
    msg = bot.send_message(message.chat.id, "What is your name?", reply_markup=types.ReplyKeyboardRemove())
    bot.register_next_step_handler(msg, get_name, user_data)

def get_name(message, user_data):
    user_data["name"] = message.text
    msg = bot.send_message(message.chat.id, "Please provide your phone number or Telegram username for contact:")
    bot.register_next_step_handler(msg, get_number, user_data)

def get_number(message, user_data):
    user_data["number"] = message.text
    msg = bot.send_message(message.chat.id, "Briefly describe your task")
    bot.register_next_step_handler(msg, get_task, user_data)

def get_task(message, user_data):
    user_data["task"] = message.text
    bot.send_message(message.chat.id, "Thank you! Your request has been recived, a manager will contact you soon.", reply_markup=markup)
    bot.send_message(ADMIN_ID, f"Name: {user_data['name']}, number: {user_data['number']}, task: {user_data['task']}")
    
    
bot.infinity_polling()
