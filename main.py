from os import getenv
from dotenv import load_dotenv
import telebot
import requests

load_dotenv()

TOKEN = getenv("TOKEN")
UID = getenv("UID")
API_URI = getenv("API_URI")
API_HOST = getenv("API_HOST")
API_PORT = getenv("API_PORT")
AI_MODEL = getenv("AI_MODEL")
SYSTEM_PROMPT = getenv("SYSTEM_PROMPT")
URI = f"http://{API_HOST}:{API_PORT}/{API_URI}"

bot = telebot.TeleBot(TOKEN)

def check_owner(msg):
    if str(msg.from_user.id) != str(UID):
        return False
    return True

@bot.message_handler()
def generate(msg):
    if check_owner(msg):
        req = requests.post(URI, json = {
            'model': AI_MODEL,
            'prompt': SYSTEM_PROMPT + "\n" + msg.text,
            'stream': False
            })
        bot.send_message(msg.from_user.id, req.json()['response'])
    else:
        bot.send_message(msg.from_user.id, "Fuck you!")

bot.infinity_polling()
