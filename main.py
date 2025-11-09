import os
from flask import Flask
from telegram.ext import Updater, MessageHandler, Filters

CHANNEL_ID = os.environ.get("CHANNEL_ID")
BOT_TOKEN = os.environ.get("BOT_TOKEN")

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

def forward(update, context):
    if update.message.chat.type != "private":
        return
    if update.message.text:
        context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=f"Anonymous:\n{update.message.text}"
        )

def start_bot():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.text & Filters.private, forward))
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    import threading
    bot_thread = threading.Thread(target=start_bot)
    bot_thread.start()
    app.run(host="0.0.0.0", port=10000)
