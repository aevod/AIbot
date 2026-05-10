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
history = []
history.append({
        'role': 'system',
        'content': SYSTEM_PROMPT
    })

def check_owner(msg):
    if str(msg.from_user.id) != str(UID):
        return False
    return True

@bot.message_handler(commands = ['new'])
def clear_session(msg):
    if check_owner(msg):
        history[:] = [history[0]]
        bot.reply_to(msg, 'История очищена');

@bot.message_handler()
def generate(msg):
    if check_owner(msg):
        history.append({
                'role': 'user',
                'content': msg.text
            })
        req = requests.post(URI, json = {
            'model': AI_MODEL,
            'stream': False,
            'messages': history
            })
        bot.send_message(msg.from_user.id, req.json()['message']['content'])
        history.append(req.json()['message'])
        if len(history) > 15:
            history[:] = [history[0]] + history[-15:]
        print(history)
    else:
        bot.send_message(msg.from_user.id, "Fuck you!")

bot.infinity_polling()
