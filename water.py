import telebot
import threading
import time

TOKEN = "8040800078:AAHFosEMJmot5RU9aBCnpc5fMN9tKGmZRwg"
bot = telebot.TeleBot(TOKEN)

goal = 2000  
users = {} 


@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id
    users[user_id] = 0
    bot.send_message(
        user_id,
        f"выпей {goal} мл водочки\n"
        f"Напиши /drank 300 чтобы добавить воду."
    )


@bot.message_handler(commands=['drank'])
def drank(message):
    user_id = message.chat.id

    try:
        amount = int(message.text.split()[1])
    except:
        bot.reply_to(message, "Используй формат: /drank 300")
        return

    users[user_id] += amount
    remaining = goal - users[user_id]

    if remaining > 0:
        bot.send_message(
            user_id,
            f" Ты выпил {amount} мл.\n"
            f"Осталось {remaining} мл."
        )
    else:
        bot.send_message(user_id,"красава")

def hourly_reminder():
    while True:
        for user_id in users:
            remaining = goal - users[user_id]
            if remaining > 0:

                    bot.send_message(
                        user_id,
                        "Напоминание!\n"
                        f"Тебе осталось выпить {remaining} мл воды."
                    )

        time.sleep(5)  

threading.Thread(target=hourly_reminder, daemon=True).start()

bot.polling()
