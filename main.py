import telebot


BOT_TOKEN = 8407285717:AAETujurb4JgYd33i990rVFUx_lbArmgzg0
ADMIN_ID = 463942368

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Это аудиотренажёр для практики русского языка.\n\n"
        "Слушай задания и записывай ответы голосом."
    )

@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    bot.forward_message(
        chat_id=ADMIN_ID,
        from_chat_id=message.chat.id,
        message_id=message.message_id
    )
    bot.send_message(
        message.chat.id,
        "Аудио получено. Продолжай тренировку."
    )

bot.polling(none_stop=True)
