from os import getenv
from dotenv import load_dotenv
from google import genai
import telebot

load_dotenv()

TOKEN = getenv("TOKEN")
UID = getenv("UID")
AI_MODEL = getenv("AI_MODEL")
API_KEY = getenv("API_KEY")
SYSTEM_PROMPT = getenv("SYSTEM_PROMPT")

bot = telebot.TeleBot(TOKEN)
gAI = genai.Client(api_key = API_KEY)
chat = gAI.chats.create(
        model = AI_MODEL,
        config = {
                "system_instruction": SYSTEM_PROMPT
            }
        )

def check_owner(msg):
    if str(msg.from_user.id) != str(UID):
        return False
    return True

@bot.message_handler(commands = ['new'])
def clear_session(msg):
    if check_owner(msg):
        global chat
        chat = gAI.chats.create(
                model = AI_MODEL,
                config = {
                        "system_instruction": SYSTEM_PROMPT
                    }
                )
        bot.reply_to(msg, 'История очищена')

@bot.message_handler()
def generate(msg):
    if check_owner(msg):
        res = chat.send_message(msg.text)
        bot.send_message(msg.from_user.id, res.text)
    else:
        bot.send_message(msg.from_user.id, "Fuck you!")

bot.infinity_polling()
